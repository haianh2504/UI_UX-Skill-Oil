"""Run the oiloil CLI against a loopback server, with isolated fake credentials.

No real API calls, login state or credits are used. Filesystem faults happen after
the server has accepted a request, to exercise recovery of a charged response.
"""
import base64
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import threading
import unittest
from uuid import UUID

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/oiloil-image.mjs'
NODE = shutil.which('node')
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII=')
ACCOUNT = 'https://ui.oiloil.org/account/?tab=images'
LOGIN = 'npx github:oil-oil/oil-cli login'


@unittest.skipUnless(NODE, 'Node is required')
class OiloilImageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='oil-image-test-English #%-')
        self.addCleanup(self.temp.cleanup)
        self.cwd = Path(self.temp.name).resolve()
        self.env = dict(os.environ)
        for key in ('OIL_TOKEN', 'OIL_API', 'OIL_IMAGE_API', 'XDG_CONFIG_HOME', 'APPDATA', 'NODE_OPTIONS'):
            self.env.pop(key, None)
        self.env.update(OIL_TOKEN='fake-test-token', XDG_CONFIG_HOME=str(self.cwd / 'config'),
                        APPDATA=str(self.cwd / 'config'), TMPDIR=str(self.cwd),
                        TMP=str(self.cwd), TEMP=str(self.cwd), OIL_API='https://ui.oiloil.org')
        self.requests = []
        self.status = 200
        self.payload = {'image': {'mime_type': 'image/png', 'data': base64.b64encode(PNG).decode()},
                        'size': '1K', 'usage': {'credits': 7, 'balance': 93}}
        self.request_status = {'request_id': 'req-test', 'state': 'completed', 'credits': 7, 'run_id': None}
        self.raw = None
        self.response_headers = {}
        self.disconnect = self.hang = self.redirect = False
        self.before_response = None
        self.release = threading.Event()
        owner = self

        class Handler(BaseHTTPRequestHandler):
            def serve(self):
                body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
                owner.requests.append({'path': self.path, 'method': self.command,
                                       'headers': dict(self.headers), 'body': json.loads(body) if body else None})
                if owner.disconnect:
                    self.connection.shutdown(socket.SHUT_RDWR)
                    self.connection.close()
                    return
                if owner.hang:
                    owner.release.wait(5)
                    return
                if owner.before_response:
                    owner.before_response()
                default = (owner.request_status if self.command == 'GET' and self.path.startswith('/v1/requests/')
                           else {'skills': {'oil-ui-pro': {'latest': '99.0.0'}}} if self.path == '/gallery/api/store/versions'
                           else {'balance': 93} if self.command == 'GET' else owner.payload)
                data = (owner.raw if owner.raw is not None else json.dumps(default)).encode('utf-8')
                self.send_response(307 if owner.redirect else owner.status)
                if owner.redirect:
                    self.send_header('Location', owner.base + '/redirected')
                self.send_header('Content-Type', 'application/json')
                for header_name, header_value in owner.response_headers.items():
                    self.send_header(header_name, header_value)
                self.send_header('Content-Length', len(data))
                self.end_headers()
                try:
                    self.wfile.write(data)
                except (BrokenPipeError, ConnectionResetError):
                    pass

            do_POST = do_GET = serve

            def log_message(self, *_):
                pass

        self.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, kwargs={'poll_interval': 0.02}, daemon=True)
        self.thread.start()
        self.base = f'http://127.0.0.1:{self.server.server_port}'
        self.env['OIL_IMAGE_API'] = self.base + '///'
        self.addCleanup(self.stop_server)

    def stop_server(self):
        self.release.set()
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def call(self, *args, preload=None, script=SCRIPT):
        command = [NODE]
        if preload:
            command += ['--import', preload.as_uri()]
        result = subprocess.run([*command, str(script), *args], cwd=self.cwd, env=self.env,
                                capture_output=True, text=True, encoding='utf-8', timeout=15)
        for token in ('fake-test-token', 'config-test-token'):
            self.assertNotIn(token, result.stdout + result.stderr)
        self.assertNotIn('at async ', result.stderr)
        self.assertNotIn('file://', result.stderr)
        return result

    def evaluate(self, source):
        result = subprocess.run([NODE, '--input-type=module', '-e',
                                 f'import * as cli from {json.dumps(SCRIPT.as_uri())};\n' + source],
                                cwd=self.cwd, env=self.env, capture_output=True, text=True,
                                encoding='utf-8', timeout=15, check=True)
        return json.loads(result.stdout)

    def recovery_files(self):
        return list(self.cwd.glob('oiloil-image-*/response.json')) + list(self.cwd.glob('assets/oiloil-response-*.json'))

    def request_files(self):
        return list(self.cwd.glob('oiloil-image-*/request.json'))

    def assert_image(self, result, relative='assets/generated.png', data=PNG):
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        file = self.cwd / relative
        self.assertEqual(file.read_bytes(), data)
        self.assertEqual(result.stdout, f'Image saved to {json.dumps(str(file), ensure_ascii=False)}; charged 7 credits, 93 credits remaining.\n')

    def test_help_is_available_without_login_and_has_generic_examples(self):
        self.env.pop('OIL_TOKEN')
        for args in ((), ('--help',), ('image', '-h'), ('balance', '--help'), ('status', '--help'), ('pref', '--help')):
            result = self.call(*args)
            self.assertEqual(result.returncode, 0)
            for text in ('image', 'balance', 'status', 'pref', 'preferences.json', 'idempotency key', 'multiples of 16', '--ref', '2 MiB', '--name=value',
                         '250000', 'OIL_TOKEN', 'OIL_API', 'OIL_IMAGE_API', 'XDG_CONFIG_HOME', 'APPDATA',
                         LOGIN, ACCOUNT, 'medium', 'Exit codes'):
                self.assertIn(text, result.stdout)
            for text in ('unit price', 'rate', 'markup', 'quality <', '--quality'):
                self.assertNotIn(text, result.stdout)
        self.assertEqual(self.requests, [])

    def test_generate_uses_exact_api_contract_and_fresh_uuid(self):
        self.assert_image(self.call('image', '<image prompt>'))
        second = self.call('image', '<image prompt>')
        self.assert_image(second, 'assets/generated-1.png')
        keys = []
        for request in self.requests:
            self.assertEqual((request['method'], request['path']), ('POST', '/v1/images'))
            self.assertEqual(request['body'], {'prompt': '<image prompt>', 'size': '1K'})
            self.assertEqual(request['headers']['Authorization'], 'Bearer fake-test-token')
            self.assertEqual(request['headers']['Content-Type'], 'application/json')
            key = request['headers']['Idempotency-Key']
            self.assertEqual(UUID(key).version, 4)
            keys.append(key)
        self.assertNotEqual(*keys)
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(self.request_files(), [])

    def test_background_is_passed_through_and_auto_uses_the_server_default(self):
        for value in ('transparent', 'opaque', 'auto'):
            with self.subTest(value=value):
                result = self.call('image', '<prompt>', '--background', value)
                self.assertEqual(result.returncode, 0, result.stderr)
                body = self.requests[-1]['body']
                if value == 'auto':
                    self.assertNotIn('background', body)
                else:
                    self.assertEqual(body['background'], value)

    def test_balance_sends_get_without_body_or_idempotency_key(self):
        result = self.call('balance')
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, 'oiloil balance: 93 credits.\n', ''))
        request = self.requests[0]
        self.assertEqual((request['path'], request['method'], request['body']), ('/v1/credits', 'GET', None))
        self.assertNotIn('Idempotency-Key', request['headers'])
        self.assertEqual(self.recovery_files(), [])

    def test_status_queries_the_original_idempotency_key(self):
        key = '00000000-0000-4000-8000-000000000000'
        result = self.call('status', key)
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (0, 'Original request status: completed; request ID: req-test; 7 credits settled. The image has expired or the request predates result recovery and cannot be retrieved with status.\n', ''))
        request = self.requests[0]
        self.assertEqual((request['path'], request['method'], request['body']),
                         (f'/v1/requests/{key}?endpoint=images', 'GET', None))
        self.assertNotIn('Idempotency-Key', request['headers'])
        self.request_status.update(state='failed', credits=0)
        result = self.call('status', key)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('failed', result.stdout)
        self.assertIn('new idempotency key', result.stdout)

    def test_status_recovers_completed_image_after_disconnect(self):
        self.disconnect = True
        result = self.call('image', '<image prompt>', '--out', 'assets/lost.png')
        self.assertEqual(result.returncode, 6)
        self.assertIn('--out', result.stderr)
        key = self.requests[0]['headers']['Idempotency-Key']
        self.disconnect = False
        self.request_status.update(**self.payload)
        result = self.call('status', key)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('image can be recovered', result.stdout)
        self.assertFalse((self.cwd / 'assets/lost.png').exists())
        before = len(self.requests)
        self.assert_image(self.call('status', key, '--out', 'assets/lost.png'), 'assets/lost.png')
        self.assertTrue(all(request['method'] == 'GET' for request in self.requests[before:]))
        self.assertEqual(len([request for request in self.requests if request['method'] == 'POST']), 1)
        self.assertEqual(self.recovery_files(), [])
        files = self.request_files()
        self.assertEqual(len(files), 1)
        self.assertEqual(json.loads(files[0].read_text(encoding='utf-8'))['idempotency_key'], key)

    def test_completed_status_without_image_cannot_be_saved(self):
        key = '00000000-0000-4000-8000-000000000000'
        result = self.call('status', key)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('cannot be retrieved with status', result.stdout)
        result = self.call('status', key, '--out', 'assets/generated.png')
        self.assertEqual(result.returncode, 7)
        self.assertIn('cannot be retrieved with status', result.stderr)
        self.assertNotIn('Generation response retained', result.stderr)
        self.assertFalse((self.cwd / 'assets/generated.png').exists())
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(self.request_files(), [])

    def test_status_rejects_malformed_recoverable_response(self):
        self.request_status.update(image={'mime_type': 'image/avif', 'data': 'AAAA'},
                                   usage={'credits': 7, 'balance': 93})
        key = '00000000-0000-4000-8000-000000000000'
        result = self.call('status', key)
        self.assertEqual(result.returncode, 7)
        self.assertIn('invalid image format or payload', result.stderr)
        self.assertFalse((self.cwd / 'assets/generated.png').exists())

    def test_gallery_and_image_api_environment_can_coexist(self):
        self.env['OIL_API'] = self.base + '/gallery'
        code = ("import importlib.util,json\n"
                f"spec=importlib.util.spec_from_file_location('check_update', {json.dumps(str(ROOT / 'scripts/check_update.py'))})\n"
                "module=importlib.util.module_from_spec(spec)\n"
                "spec.loader.exec_module(module)\n"
                "print(json.dumps(module.fetch('oil-ui-pro')))")
        result = subprocess.run([__import__('sys').executable, '-c', code], cwd=self.cwd, env=self.env,
                                capture_output=True, text=True, encoding='utf-8', timeout=15, check=True)
        self.assertEqual(json.loads(result.stdout), {'latest': '99.0.0', 'free': False, 'companions': []})
        self.assertEqual(self.requests[-1]['path'], '/gallery/api/store/versions')
        self.call('balance')
        self.assertEqual(self.requests[-1]['path'], '/v1/credits')

    def test_status_rejects_positive_credits_before_completion(self):
        key = '00000000-0000-4000-8000-000000000000'
        for state in ('running', 'failed'):
            with self.subTest(state=state):
                self.request_status.update(state=state, credits=7)
                result = self.call('status', key)
                self.assertEqual(result.returncode, 7, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn('did not return a valid status for the original request', result.stderr)
                self.assertNotIn('new idempotency key', result.stderr)

    def test_cli_runs_through_a_linked_skill_directory(self):
        link = self.cwd / 'linked-skill'
        try:
            link.symlink_to(ROOT, target_is_directory=True)
        except OSError as error:
            self.skipTest(f'Symlinks unavailable: {error}')
        self.assert_image(self.call('image', '<prompt>', script=link / 'scripts/oiloil-image.mjs'))
        self.env['NODE_OPTIONS'] = '--preserve-symlinks-main'
        self.assert_image(self.call('image', '<prompt>', script=link / 'scripts/oiloil-image.mjs'), 'assets/generated-1.png')

    def test_argument_forms_and_size_normalization(self):
        cases = [(['--size=2k', 'image', '-p', '<prompt>', '-o=result.png'], '2K', '<prompt>'),
                 (['image', '<first segment>', '<second segment>', '--size', '1024 X 1536'], '1024x1536', '<first segment> <second segment>'),
                 (['-s', '1024×1536', 'image', '--', '-<prompt>'], '1024x1536', '-<prompt>'),
                 (['image', '--', '--help'], '1K', '--help'),
                 (['image', '--prompt=<prompt>', '--size=4k'], '4K', '<prompt>'),
                 (['image', '<prompt>', '--size=1024x640'], '1024x640', '<prompt>'),
                 (['image', '<prompt>', '--size=3840x2160'], '3840x2160', '<prompt>')]
        for args, size, prompt in cases:
            with self.subTest(args=args):
                result = self.call(*args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(self.requests[-1]['body'], {'prompt': prompt, 'size': size})

    def test_reference_accepts_supported_content_at_limit_regardless_of_suffix(self):
        for index, (mime, data) in enumerate((('image/png', PNG), ('image/jpeg', b'\xff\xd8\xff\xe0test'),
                                             ('image/webp', b'RIFF\x04\x00\x00\x00WEBPtest'))):
            with self.subTest(mime=mime):
                file = self.cwd / f'ref-{index}.bin'
                if index == 0:
                    data += b'\0' * (2 * 1024 * 1024 - len(data))
                file.write_bytes(data)
                result = self.call('image', '<edit instructions>', '--ref', str(file))
                self.assertEqual(result.returncode, 0, result.stderr)
                body = self.requests[-1]['body']
                self.assertEqual(set(body), {'prompt', 'size', 'reference_image'})
                self.assertEqual(body['reference_image'], f'data:{mime};base64,{base64.b64encode(data).decode()}')

    def test_invalid_reference_and_local_output_fail_before_request(self):
        (self.cwd / 'large.png').write_bytes(PNG + b'\0' * (2 * 1024 * 1024))
        (self.cwd / 'invalid.png').write_bytes(b'<not an image>')
        (self.cwd / 'blocked').write_text('file', encoding='utf-8')
        for args, code in ((['--ref', 'large.png'], 2), (['--ref', 'invalid.png'], 2),
                           (['--ref', 'missing.png'], 1), (['--ref', '.'], 2),
                           (['--out', 'blocked/file.png'], 1), (['--out', str(self.cwd)], 2)):
            with self.subTest(args=args):
                result = self.call('image', '<prompt>', *args)
                self.assertEqual(result.returncode, code, result.stderr)
        self.assertEqual(self.requests, [])

    def test_bad_arguments_never_send_a_request(self):
        valid_key = '00000000-0000-4000-8000-000000000000'
        for args in (['unknown'], ['image'], ['--size', '1K'], ['image', '<prompt>', '--size=auto'],
                     ['image', '<prompt>', '--size=0x1024'], ['image', '--out'],
                     ['image', '<prompt>', '--size=1000x1000'], ['image', '<prompt>', '--size=512x512'],
                     ['image', '<prompt>', '--size=1024x1023'], ['image', '<prompt>', '--size=4096x1024'],
                     ['image', '<prompt>', '--size=3840x1024'], ['image', '<prompt>', '--size=800x800'],
                     ['image', '<prompt>', '--size=3840x2176'],
                     ['image', '<prompt>', '--ref=a', '--ref=b'], ['image', '<prompt>', '--quality=medium'],
                     ['image', '--prompt=a', 'b'], ['image', 'a', '--out=assets/'],
                     ['balance', '--ref=a'], ['balance', '--timeout=0'], ['balance', '--timeout=NaN'],
                     ['status'], ['status', 'not-a-key'], ['status', valid_key, 'extra'],
                     ['status', valid_key, '--ref=a']):
            with self.subTest(args=args):
                result = self.call(*args)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn('--help', result.stderr)
        self.assertEqual(self.requests, [])

    def test_output_format_wins_and_existing_results_survive(self):
        assets = self.cwd / 'assets'
        assets.mkdir()
        (assets / 'result.png').write_bytes(b'existing png')
        (assets / 'result.webp').write_bytes(b'existing webp')
        self.payload['image']['mime_type'] = 'image/webp'
        self.assert_image(self.call('image', '<prompt>', '--out=assets/result.png'), 'assets/result-1.webp')
        self.assertEqual((assets / 'result.png').read_bytes(), b'existing png')
        self.assertEqual((assets / 'result.webp').read_bytes(), b'existing webp')
        self.assert_image(self.call('image', '<prompt>', '--out=assets/no-extension'), 'assets/no-extension.webp')

    def test_large_generated_response_does_not_overflow_base64_validation(self):
        data = PNG + b'\0' * (8 * 1024 * 1024)
        self.payload['image']['data'] = base64.b64encode(data).decode()
        self.assert_image(self.call('image', '<prompt>', '--size=4K'), data=data)
        self.assertEqual(self.recovery_files(), [])

    def test_jpeg_alias_and_case_are_preserved_when_the_format_matches(self):
        self.payload['image']['mime_type'] = 'image/jpeg'
        self.assert_image(self.call('image', '<prompt>', '-o', 'assets/result.JPEG'), 'assets/result.JPEG')
        self.assert_image(self.call('image', '<prompt>', '-o', 'assets/result.png'), 'assets/result.jpg')

    def test_environment_token_takes_priority_and_config_api_is_ignored(self):
        config = self.cwd / 'config/oil/config.json'
        config.parent.mkdir(parents=True)
        config.write_text(json.dumps({'token': ' config-test-token ', 'api': 'http://invalid.example'}), encoding='utf-8')
        self.assertEqual(self.call('balance').returncode, 0)
        self.assertEqual(self.requests[-1]['headers']['Authorization'], 'Bearer fake-test-token')
        self.env['OIL_TOKEN'] = '  '
        for args in (('balance',), ('image', '<prompt>')):
            self.assertEqual(self.call(*args).returncode, 0)
            self.assertEqual(self.requests[-1]['headers']['Authorization'], 'Bearer config-test-token')

    def test_config_locations_for_xdg_default_and_windows(self):
        cases = [[{}, 'linux', '/test-user'], [{'XDG_CONFIG_HOME': '/xdg'}, 'darwin', '/test-user'],
                 [{'APPDATA': 'C:\\roaming', 'XDG_CONFIG_HOME': 'C:\\ignored'}, 'win32', 'C:\\user'],
                 [{}, 'win32', 'C:\\user']]
        result = self.evaluate(f'console.log(JSON.stringify({json.dumps(cases)}.map(args => cli.tokenConfigPath(...args))));')
        self.assertEqual(result, ['/test-user/.config/oil/config.json', '/xdg/oil/config.json',
                                  'C:\\roaming\\oil\\config.json', 'C:\\user\\AppData\\Roaming\\oil\\config.json'])
        config = self.cwd / 'test-user/.config/oil/config.json'
        config.parent.mkdir(parents=True)
        config.write_text('{"token":"config-test-token"}', encoding='utf-8')
        # Read an explicit fake home; never inspect the user's real CLI config.
        self.assertTrue(self.evaluate(f'console.log(JSON.stringify((await cli.readOilToken({{}}, "linux", {json.dumps(str(config.parents[2]))})) === "config-test-token"));'))

    def test_skill_guides_login_before_generation(self):
        text = (ROOT / 'references/media.md').read_text(encoding='utf-8')
        self.assertIn('oiloil-image.mjs balance', text)
        self.assertIn(LOGIN, text)
        self.assertIn(ACCOUNT, text)
        self.assertIn('wait for browser authorization before continuing the task', text)
        self.assertIn('mention this once', text)

    def test_missing_empty_or_malformed_config_explains_login_without_requests(self):
        self.env.pop('OIL_TOKEN')
        config = self.cwd / 'config/oil/config.json'
        config.parent.mkdir(parents=True)
        for raw in (None, '{', 'null', '[]', '{}', '{"token":42}', '{"token":"  "}'):
            with self.subTest(raw=raw):
                if raw is not None:
                    config.write_text(raw, encoding='utf-8')
                for command in ('balance', 'image'):
                    result = self.call(command, *(['<prompt>'] if command == 'image' else []))
                    self.assertEqual(result.returncode, 3)
                    self.assertIn('Not logged in to oiloil', result.stderr)
                    self.assertIn(LOGIN, result.stderr)
                    self.assertIn(ACCOUNT, result.stderr)
                    self.assertEqual(len(result.stderr.splitlines()), 1)
        self.assertEqual(self.requests, [])

    def test_auth_and_balance_errors_have_distinct_codes_and_no_upstream_text(self):
        for status, code, text in ((401, 5, 'login has expired'), (402, 4, 'balance is insufficient')):
            with self.subTest(status=status):
                self.status = status
                self.raw = '<upstream private text>'
                result = self.call('image', '<prompt>')
                self.assertEqual(result.returncode, code)
                self.assertEqual(result.stdout, '')
                self.assertIn(text, result.stderr)
                self.assertIn(ACCOUNT, result.stderr)
                self.assertNotIn('upstream', result.stderr)
                self.assertEqual(len(result.stderr.splitlines()), 1)
                if status == 401:
                    self.assertIn(LOGIN, result.stderr)
        self.assertEqual(len(self.requests), 2)
        self.assertEqual(self.recovery_files(), [])

    def test_recovery_command_quotes_literal_paths_for_the_shell(self):
        quoted = self.evaluate("""console.log(JSON.stringify({
          posix: cli.shellQuote("a$b'c", "linux"),
          powershell: cli.shellQuote("a$b'c", "win32")
        }));""")
        self.assertEqual(quoted['posix'], "'a$b'\\''c'")
        self.assertEqual(quoted['powershell'], "'a$b''c'")
        self.disconnect = True
        result = self.call('image', '<prompt>', '--out', 'assets/$literal.webp')
        self.assertEqual(result.returncode, 6)
        self.assertIn(f"--out '{self.cwd.as_posix()}/assets/$literal.webp'", result.stderr)

    def test_transport_failure_preserves_the_key_for_status_without_retrying(self):
        self.disconnect = True
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 6)
        self.assertIn('charge status is unknown', result.stderr)
        self.assertIn(ACCOUNT, result.stderr)
        self.assertEqual(len(self.requests), 1)
        self.assertEqual(self.recovery_files(), [])
        key = self.requests[0]['headers']['Idempotency-Key']
        self.assertIn(f'status {key}', result.stderr)
        files = self.request_files()
        self.assertEqual(len(files), 1)
        metadata = json.loads(files[0].read_text(encoding='utf-8'))
        self.assertEqual(metadata, {'endpoint': 'images', 'idempotency_key': key})
        self.assertNotIn('<prompt>', files[0].read_text(encoding='utf-8'))

        self.disconnect = False
        self.request_status.update(state='running', credits=0)
        status = self.call('status', key)
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertIn('running', status.stdout)
        self.assertIn('do not generate again', status.stdout)

        self.disconnect = True
        result = self.call('balance')
        self.assertEqual(result.returncode, 6)
        self.assertIn('balance is temporarily unavailable', result.stderr)

    def test_timeout_aborts_once(self):
        self.hang = True
        result = self.call('image', '<prompt>', '--timeout=100')
        self.release.set()
        self.assertEqual(result.returncode, 6)
        self.assertIn('request timed out', result.stderr)
        self.assertEqual(len(self.requests), 1)

    def test_redirects_do_not_forward_token_or_resubmit(self):
        self.redirect = True
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 6)
        self.assertEqual(len(self.requests), 1)

    def test_definite_http_failures_do_not_create_paid_response_recovery(self):
        self.status = 400
        self.raw = json.dumps({'error': {'message': 'size exceeds the supported range'}})
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn('size exceeds the supported range', result.stderr)
        self.assertNotIn('do not generate again', result.stderr)
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(self.request_files(), [])

        self.status = 429
        self.raw = json.dumps({'error': {'message': 'Image-generation request limit reached today (100 per 24h)'}})
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 7, result.stderr)
        self.assertIn('HTTP 429', result.stderr)
        self.assertIn('Image-generation request limit reached today', result.stderr)
        self.assertNotIn('do not generate again', result.stderr)
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(self.request_files(), [])

    def test_idempotency_conflict_retains_the_key_but_not_an_error_response(self):
        self.status = 409
        self.raw = json.dumps({'error': {'message': 'request_in_progress'}})
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 7, result.stderr)
        key = self.requests[0]['headers']['Idempotency-Key']
        self.assertIn(f'status {key}', result.stderr)
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(len(self.request_files()), 1)

    def test_bad_api_address_is_rejected_before_request(self):
        for address in ('file:///tmp/test', 'http://user:secret@localhost', self.base + '?token=secret', 'invalid'):
            self.env['OIL_IMAGE_API'] = address
            result = self.call('balance')
            self.assertEqual(result.returncode, 2)
            self.assertNotIn('secret', result.stderr)
        self.assertEqual(self.requests, [])

    def test_post_response_output_failure_saves_to_recovery_directory(self):
        def block_output():
            (self.cwd / 'assets').rmdir()
            (self.cwd / 'assets').write_text('blocked after request', encoding='utf-8')
        self.before_response = block_output
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 1)
        self.assertIn('requested output path could not be written; the image was saved to a fallback directory', result.stdout)
        actual = json.loads(result.stdout.split('Image saved to ', 1)[1].split(';', 1)[0])
        self.assertEqual(Path(actual).read_bytes(), PNG)
        files = self.recovery_files()
        self.assertEqual(len(files), 1)
        self.assertEqual(json.loads(files[0].read_text(encoding='utf-8')), self.payload)

    def test_missing_usage_does_not_discard_the_image_or_response(self):
        self.payload.pop('usage')
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 7)
        self.assertEqual((self.cwd / 'assets/generated.png').read_bytes(), PNG)
        self.assertIn('Image saved to', result.stderr)
        self.assertIn('do not generate again', result.stderr)
        self.assertEqual(json.loads(self.recovery_files()[0].read_text(encoding='utf-8')), self.payload)

    def test_invalid_paid_response_is_preserved_verbatim(self):
        for raw in ('<malformed response>', json.dumps({'image': {'mime_type': 'image/avif', 'data': 'AAAA'}}),
                    json.dumps({'image': {'mime_type': 'constructor', 'data': 'AAAA'}}),
                    json.dumps({'image': {'mime_type': 'image/png', 'data': '!bad!'}})):
            with self.subTest(raw=raw):
                self.raw = raw
                previous = set(self.recovery_files())
                result = self.call('image', '<prompt>')
                self.assertEqual(result.returncode, 7)
                files = set(self.recovery_files()) - previous
                self.assertEqual(len(files), 1)
                file = files.pop()
                self.assertEqual(file.read_text(encoding='utf-8'), raw)
                self.assertIn(json.dumps(str(file), ensure_ascii=False), result.stderr)
                self.assertIn('do not generate again', result.stderr)

    def test_both_image_writes_failing_leave_the_received_response(self):
        shim = self.cwd / 'fail-image-writes.mjs'
        shim.write_text('''import fs from 'node:fs/promises';
const realOpen = fs.open;
fs.open = async (file, ...args) => {
  if (String(file).endsWith('.png')) throw Object.assign(new Error('fixture'), {code: 'ENOSPC'});
  return realOpen(file, ...args);
};''', encoding='utf-8')
        result = self.call('image', '<prompt>', preload=shim)
        self.assertEqual(result.returncode, 8)
        files = self.recovery_files()
        self.assertEqual(len(files), 1)
        self.assertEqual(json.loads(files[0].read_text(encoding='utf-8')), self.payload)
        self.assertIn(json.dumps(str(files[0]), ensure_ascii=False), result.stderr)
        self.assertNotIn('fixture', result.stderr)
        self.assertEqual(len(self.requests), 1)

    def test_response_write_failure_uses_a_second_location(self):
        shim = self.cwd / 'fail-response-write.mjs'
        shim.write_text('''import fs from 'node:fs/promises';
const realOpen = fs.open;
fs.open = async (file, ...args) => {
  const handle = await realOpen(file, ...args);
  if (String(file).endsWith('response.json')) handle.writeFile = async () => { throw new Error('fixture'); };
  return handle;
};''', encoding='utf-8')
        self.raw = '<malformed response to preserve>'
        result = self.call('image', '<prompt>', preload=shim)
        self.assertEqual(result.returncode, 7)
        backups = list(self.cwd.glob('assets/oiloil-response-*.json'))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(encoding='utf-8'), self.raw)
        self.assertIn(json.dumps(str(backups[0]), ensure_ascii=False), result.stderr)

    def test_default_timeouts_match_server_budget(self):
        timeouts = self.evaluate("""console.log(JSON.stringify({
          image: cli.parseArgs(['image', '<prompt>']).opts.timeout,
          balance: cli.parseArgs(['balance']).opts.timeout,
          status: cli.parseArgs(['status', '00000000-0000-4000-8000-000000000000']).opts.timeout
        }));""")
        self.assertEqual(timeouts, {'image': 250000, 'balance': 10000, 'status': 10000})

    def test_structured_5xx_known_codes_clean_up_and_never_leak_upstream(self):
        cases = [
            (504, 'timeout', 'oiloil image generation timed out (HTTP 504); no image was received and no credits were charged. Retry later.'),
            (502, 'upstream_error', 'oiloil is temporarily busy or unavailable (HTTP 502); no image was received and no credits were charged. Retry later.'),
        ]
        for status, code, expected in cases:
            with self.subTest(status=status, code=code):
                before = len(self.requests)
                self.status = status
                self.raw = json.dumps({
                    'request_id': 'req_0123abcd',
                    'error': {'code': code, 'message': '<upstream secret> yir zenmux openai aigocode provider'},
                })
                result = self.call('image', '<prompt>')
                self.assertEqual(result.returncode, 7)
                self.assertEqual(result.stdout, '')
                self.assertEqual(result.stderr.strip(), expected)
                for forbidden in ('Recover the returned result first', 'Generation response retained', 'status', 'upstream secret', 'yir', 'zenmux', 'openai', 'aigocode', 'provider'):
                    self.assertNotIn(forbidden, result.stderr)
                self.assertEqual(self.recovery_files(), [])
                self.assertEqual(self.request_files(), [])
                self.assertEqual(len(self.requests) - before, 1)

    def test_unstructured_or_unknown_5xx_keeps_status_key_without_response_file_or_leak(self):
        cases = [
            (503, json.dumps({'request_id': 'req_0123abcd', 'error': {'code': 'unavailable', 'message': '<provider detail> aigocode'}})),
            (500, json.dumps({'request_id': 'req_0123abcd', 'error': {'code': 'timeout', 'message': '<provider detail>'}})),
            (503, '<provider detail> yir zenmux openai'),
            (504, '<html><body>504 Gateway Time-out <provider detail></body></html>'),
            (504, json.dumps({'error': {'code': 'timeout', 'message': '<provider detail>'}})),
            (504, json.dumps({'request_id': 'bad-id', 'error': {'code': 'timeout', 'message': '<provider detail>'}})),
            (500, json.dumps({'request_id': 'req_0123abcd', 'error': {'code': 'internal_error', 'message': '<provider detail>'}})),
        ]
        for status, raw in cases:
            with self.subTest(status=status, raw=raw[:40]):
                before_requests = len(self.requests)
                before_files = set(self.request_files())
                self.status = status
                self.raw = raw
                result = self.call('image', '<prompt>')
                self.assertEqual(result.returncode, 7)
                self.assertEqual(result.stdout, '')
                self.assertEqual(len(self.requests) - before_requests, 1)
                key = self.requests[-1]['headers']['Idempotency-Key']
                self.assertIn(f'HTTP {status}', result.stderr)
                self.assertIn('charge status is unknown', result.stderr)
                self.assertIn(ACCOUNT, result.stderr)
                self.assertIn(f'status {key}', result.stderr)
                for forbidden in ('provider detail', 'yir', 'zenmux', 'openai', 'aigocode', 'Recover the returned result first', 'Generation response retained'):
                    self.assertNotIn(forbidden, result.stderr)
                self.assertEqual(self.recovery_files(), [])
                new_request_files = set(self.request_files()) - before_files
                self.assertEqual(len(new_request_files), 1)
                metadata = json.loads(new_request_files.pop().read_text(encoding='utf-8'))
                self.assertEqual(metadata, {'endpoint': 'images', 'idempotency_key': key})

    def test_400_and_429_map_known_codes_and_redact_provider_text(self):
        self.status = 429
        self.response_headers = {'Retry-After': '30'}
        self.raw = json.dumps({
            'request_id': 'req_abcdef12',
            'error': {'code': 'rate_limit_exceeded', 'message': 'yir zenmux openai 429'},
        })
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 7)
        self.assertIn('oiloil request rate or quota limit reached (HTTP 429)', result.stderr)
        self.assertIn('no credits were charged', result.stderr)
        for forbidden in ('yir', 'zenmux', 'openai', 'Recover the returned result first'):
            self.assertNotIn(forbidden, result.stderr)
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(self.request_files(), [])

        self.response_headers = {}
        self.raw = json.dumps({
            'request_id': 'req_abcdef12',
            'error': {'code': 'cost_budget_exceeded', 'message': 'zenmux budget hit'},
        })
        result = self.call('image', '<prompt>')
        self.assertEqual(result.returncode, 7)
        self.assertIn('current oiloil image-generation quota has been reached (HTTP 429)', result.stderr)
        self.assertNotIn('zenmux', result.stderr)

        dirty_cases = [
            ('OpenAI rejected prompt', 'OpenAI'),
            ('yir upstream error', 'yir'),
            ('zenmux channel rate limit', 'zenmux'),
            ('upstream error', 'upstream'),
            ('model service rate limit', 'model service'),
            ('vendor error', 'vendor'),
            ('channel maintenance', 'channel'),
            ('route congestion', 'route'),
            ('aigocode rate-limited', 'aigocode'),
            ('ZenMuxError exception', 'ZenMuxError'),
            ('OpenAIError failure', 'OpenAIError'),
            ('YirTimeout timeout', 'YirTimeout'),
            ('Error: boom\n    at handler (/app/index.js:12:3)', 'handler'),
        ]
        for status, expected_code in ((400, 2), (429, 7)):
            for dirty, marker in dirty_cases:
                with self.subTest(status=status, dirty=dirty):
                    self.status = status
                    self.raw = json.dumps({'error': {'message': dirty}})
                    result = self.call('image', '<prompt>')
                    self.assertEqual(result.returncode, expected_code)
                    self.assertNotIn(marker, result.stderr)
                    self.assertNotIn('/app/index.js', result.stderr)
                    self.assertEqual(self.recovery_files(), [])
                    self.assertEqual(self.request_files(), [])

    def test_status_5xx_structured_and_unstructured_never_leak_or_leave_files(self):
        key = '00000000-0000-4000-8000-000000000000'
        cases = [
            (504, json.dumps({'request_id': 'req_0123abcd', 'error': {'code': 'timeout', 'message': '<upstream secret>'}})),
            (502, json.dumps({'request_id': 'req_0123abcd', 'error': {'code': 'upstream_error', 'message': 'ZenMuxError'}})),
            (503, json.dumps({'request_id': 'req_0123abcd', 'error': {'code': 'unavailable', 'message': 'aigocode down'}})),
            (503, '<html><provider detail></html>'),
        ]
        for extra_args in ((), ('--out', 'assets/recovered.png')):
            for status, raw in cases:
                with self.subTest(extra_args=extra_args, status=status):
                    self.status = status
                    self.raw = raw
                    result = self.call('status', key, *extra_args)
                    self.assertEqual(result.returncode, 7)
                    self.assertEqual(result.stdout, '')
                    self.assertIn(f'HTTP {status}', result.stderr)
                    self.assertIn('Retry the same command later', result.stderr)
                    self.assertIn('do not generate again', result.stderr)
                    for forbidden in ('no credits were charged', 'upstream secret', 'ZenMuxError', 'aigocode', 'provider detail', 'Generation response retained', 'request details are retained'):
                        self.assertNotIn(forbidden, result.stderr)
                    self.assertEqual(self.recovery_files(), [])
                    self.assertEqual(self.request_files(), [])

    def test_status_and_balance_429_use_command_specific_messages(self):
        key = '00000000-0000-4000-8000-000000000000'
        self.status = 429
        self.response_headers = {'Retry-After': '15'}
        self.raw = json.dumps({
            'request_id': 'req_abcdef12',
            'error': {'code': 'rate_limit_exceeded', 'message': 'aigocode ZenMuxError 429'},
        })

        for extra_args in ((), ('--out', 'assets/recovered.png')):
            with self.subTest(command='status', extra_args=extra_args):
                result = self.call('status', key, *extra_args)
                self.assertEqual(result.returncode, 7)
                self.assertEqual(result.stdout, '')
                self.assertEqual(
                    result.stderr.strip(),
                    'oiloil status queries are rate-limited (HTTP 429) (retry after 15s); retry the same command later and do not generate again.',
                )
                for forbidden in ('no credits were charged', 'aigocode', 'ZenMuxError', 'request details are retained'):
                    self.assertNotIn(forbidden, result.stderr)
                self.assertEqual(self.recovery_files(), [])
                self.assertEqual(self.request_files(), [])

        result = self.call('balance')
        self.assertEqual(result.returncode, 7)
        self.assertEqual(result.stdout, '')
        self.assertEqual(
            result.stderr.strip(),
            'oiloil balance queries are rate-limited (HTTP 429) (retry after 15s); retry later and continue with the task.',
        )
        for forbidden in ('no credits were charged', 'aigocode', 'ZenMuxError'):
            self.assertNotIn(forbidden, result.stderr)

    def test_status_out_disconnect_leaves_no_request_file(self):
        key = '00000000-0000-4000-8000-000000000000'
        self.disconnect = True
        result = self.call('status', key, '--out', 'assets/lost.png')
        self.assertEqual(result.returncode, 6)
        self.assertEqual(result.stdout, '')
        self.assertEqual(
            result.stderr.strip(),
            'Could not connect to oiloil or the request timed out, so the original request status is temporarily unavailable. Check the network and retry the same command; do not generate again.',
        )
        for forbidden in ('Original request idempotency key', 'request details are retained at', 'Generation response retained'):
            self.assertNotIn(forbidden, result.stderr)
        self.assertEqual(self.recovery_files(), [])
        self.assertEqual(self.request_files(), [])

    def test_invalid_balance_is_not_reported_as_success(self):
        for raw in ('{}', '{"balance":"93"}', '{"balance":-1}', 'null', '<invalid>'):
            self.raw = raw
            result = self.call('balance')
            self.assertEqual(result.returncode, 7)
            self.assertEqual(result.stdout, '')

    def test_preferences_path_for_xdg_default_and_windows(self):
        cases = [[{}, 'linux', '/test-user'],
                 [{'XDG_CONFIG_HOME': '/xdg'}, 'darwin', '/test-user'],
                 [{'APPDATA': 'C:\\roaming', 'XDG_CONFIG_HOME': 'C:\\ignored'}, 'win32', 'C:\\user'],
                 [{}, 'win32', 'C:\\user']]
        result = self.evaluate(f'console.log(JSON.stringify({json.dumps(cases)}.map(args => cli.preferencesPath(...args))));')
        self.assertEqual(result, ['/test-user/.config/oil/preferences.json',
                                  '/xdg/oil/preferences.json',
                                  'C:\\roaming\\oil\\preferences.json',
                                  'C:\\user\\AppData\\Roaming\\oil\\preferences.json'])

    def test_pref_roundtrip_clear_idempotent_and_offline(self):
        self.env.pop('OIL_TOKEN')
        self.env['OIL_IMAGE_API'] = 'invalid-not-used-by-pref'
        pref_file = self.cwd / 'config/oil/preferences.json'

        # Unset when file does not exist
        result = self.call('pref')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertIn('unset', result.stdout)
        self.assertEqual(len(result.stdout.splitlines()), 1)
        self.assertFalse(pref_file.exists())

        # Clear when file does not exist is idempotent and does not create the file
        result = self.call('pref', 'clear')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertIn('unset', result.stdout)
        self.assertFalse(pref_file.exists())

        # Set oiloil
        result = self.call('pref', 'set', 'oiloil')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertIn('oiloil', result.stdout)
        self.assertTrue(pref_file.is_file())
        self.assertEqual(json.loads(pref_file.read_text(encoding='utf-8')), {'image_tool': 'oiloil'})
        if os.name == 'posix':
            self.assertEqual(pref_file.stat().st_mode & 0o777, 0o600)

        result = self.call('pref')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('oiloil', result.stdout)
        self.assertEqual(len(result.stdout.splitlines()), 1)

        # Switch to host
        result = self.call('pref', 'set', 'host')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('host', result.stdout)
        self.assertEqual(json.loads(pref_file.read_text(encoding='utf-8')), {'image_tool': 'host'})

        result = self.call('pref')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('host', result.stdout)

        # Clear removes empty preferences.json
        result = self.call('pref', 'clear')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('unset', result.stdout)
        self.assertFalse(pref_file.exists())

        # Back to unset
        result = self.call('pref')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('unset', result.stdout)

        # No temporary files left behind and zero network requests
        self.assertEqual(list((self.cwd / 'config/oil').glob('*.tmp')), [])
        self.assertEqual(self.requests, [])

    def test_pref_preserves_other_fields_and_recovers_from_corrupt_json(self):
        self.env.pop('OIL_TOKEN')
        pref_file = self.cwd / 'config/oil/preferences.json'
        pref_file.parent.mkdir(parents=True, exist_ok=True)
        pref_file.write_text(json.dumps({'theme': 'dark', 'nested': {'k': 1}}), encoding='utf-8')

        # Unset when image_tool is absent
        result = self.call('pref')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('unset', result.stdout)

        # Set preserves existing unrelated fields
        result = self.call('pref', 'set', 'oiloil')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(pref_file.read_text(encoding='utf-8')),
                         {'theme': 'dark', 'nested': {'k': 1}, 'image_tool': 'oiloil'})

        # Clear removes only image_tool and keeps remaining fields
        result = self.call('pref', 'clear')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(pref_file.is_file())
        self.assertEqual(json.loads(pref_file.read_text(encoding='utf-8')),
                         {'theme': 'dark', 'nested': {'k': 1}})

        # Corrupt or non-object JSON is safely treated as unset and recoverable
        for raw in ('{broken', 'null', '[]', '"text"', '{"image_tool":"other"}', '{"image_tool":42}'):
            with self.subTest(raw=raw):
                pref_file.write_text(raw, encoding='utf-8')
                result = self.call('pref')
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn('unset', result.stdout)

        pref_file.write_text('{broken', encoding='utf-8')
        result = self.call('pref', 'set', 'host')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(pref_file.read_text(encoding='utf-8')), {'image_tool': 'host'})

        pref_file.write_text('{broken', encoding='utf-8')
        result = self.call('pref', 'clear')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(pref_file.exists())
        self.assertEqual(self.requests, [])

    def test_pref_invalid_arguments_return_usage_error(self):
        self.env.pop('OIL_TOKEN')
        for args in (['pref', 'get'], ['pref', 'set'], ['pref', 'set', 'other'],
                     ['pref', 'set', 'OILOIL'], ['pref', 'set', 'oiloil', 'extra'],
                     ['pref', 'clear', 'extra'], ['pref', '--', 'out'],
                     ['pref', '--timeout=1000'], ['pref', '--out=assets/a.png']):
            with self.subTest(args=args):
                result = self.call(*args)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn('--help', result.stderr)
        self.assertEqual(self.requests, [])

    def test_pref_directory_collision_fails_cleanly_without_tmp_files(self):
        self.env.pop('OIL_TOKEN')
        pref_dir = self.cwd / 'config/oil/preferences.json'
        pref_dir.mkdir(parents=True)
        for args in (('pref',), ('pref', 'set', 'oiloil'), ('pref', 'clear')):
            with self.subTest(args=args):
                result = self.call(*args)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, '')
                self.assertIn('Local operation failed', result.stderr)
        self.assertTrue(pref_dir.is_dir())
        self.assertEqual(list(pref_dir.parent.glob('*.tmp')), [])
        self.assertEqual(self.requests, [])

    def test_pref_atomic_rename_failure_preserves_original_and_cleans_tmp(self):
        self.env.pop('OIL_TOKEN')
        pref_file = self.cwd / 'config/oil/preferences.json'
        pref_file.parent.mkdir(parents=True, exist_ok=True)
        original = json.dumps({'image_tool': 'oiloil', 'theme': 'dark'}, indent=2) + '\n'
        pref_file.write_text(original, encoding='utf-8')

        shim = self.cwd / 'fail-pref-rename.mjs'
        shim.write_text('''import fs from 'node:fs/promises';
const realRename = fs.rename;
fs.rename = async (oldPath, newPath) => {
  if (String(newPath).endsWith('preferences.json')) {
    await fs.access(oldPath);
    if (!String(oldPath).includes('.preferences.')) throw new Error('unexpected tmp name');
    throw Object.assign(new Error('fixture rename failed'), { code: 'EIO' });
  }
  return realRename(oldPath, newPath);
};''', encoding='utf-8')

        result = self.call('pref', 'set', 'host', preload=shim)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, '')
        self.assertIn('Local operation failed', result.stderr)
        self.assertNotIn('fixture rename failed', result.stderr)
        self.assertEqual(pref_file.read_text(encoding='utf-8'), original)
        self.assertEqual(list(pref_file.parent.glob('*.tmp')), [])
        self.assertEqual(list(pref_file.parent.glob('.preferences.*.tmp')), [])
        self.assertEqual(self.requests, [])

    def test_pref_never_reads_or_modifies_config_json(self):
        self.env.pop('OIL_TOKEN')
        config = self.cwd / 'config/oil/config.json'
        config.parent.mkdir(parents=True, exist_ok=True)
        original = '{"token":"config-test-token","api":"https://example.invalid"}\n'
        config.write_text(original, encoding='utf-8')
        fixed_mtime = 1700000000_000000000
        os.utime(config, ns=(fixed_mtime, fixed_mtime))
        before = config.stat()

        locked = os.name == 'posix' and hasattr(os, 'geteuid') and os.geteuid() != 0
        if locked:
            config.chmod(0o000)
        try:
            for args in (('pref',), ('pref', 'set', 'oiloil'), ('pref',), ('pref', 'set', 'host'), ('pref', 'clear')):
                result = self.call(*args)
                self.assertEqual(result.returncode, 0, result.stderr)
        finally:
            if locked:
                config.chmod(0o600)

        after = config.stat()
        self.assertEqual(config.read_text(encoding='utf-8'), original)
        self.assertEqual(after.st_mtime_ns, before.st_mtime_ns)
        self.assertEqual(after.st_ino, before.st_ino)
        self.assertEqual(self.requests, [])


if __name__ == '__main__':
    unittest.main()
