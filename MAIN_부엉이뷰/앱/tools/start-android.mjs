import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';

const root = fileURLToPath(new URL('../', import.meta.url));
const sdk = process.env.ANDROID_HOME || process.env.ANDROID_SDK_ROOT;
const adb = sdk ? join(sdk, 'platform-tools', process.platform === 'win32' ? 'adb.exe' : 'adb') : 'adb';
const reverse = spawnSync(adb, ['reverse', 'tcp:4100', 'tcp:4100'], { stdio: 'inherit', windowsHide: true, timeout: 15000 });
if (reverse.error || reverse.status !== 0) {
  console.error('Android Studio의 Device Manager에서 에뮬레이터 한 대를 실행한 뒤 다시 시도하세요. ANDROID_HOME도 확인하세요.');
  process.exit(1);
}
const child = spawn(process.execPath, [join(root, 'app/node_modules/expo/bin/cli'), 'start', '--android', '--localhost', '--port', '8082'], { cwd: join(root, 'app'), stdio: 'inherit', windowsHide: true });
child.on('error', error => { console.error(error.message); process.exitCode = 1; });
child.on('exit', code => { process.exitCode = code ?? 1; });
