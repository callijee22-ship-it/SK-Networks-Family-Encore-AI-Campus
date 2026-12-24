// app.json 위에 푸시 설정을 덧붙인다.
// google-services.json(Firebase 콘솔에서 받은 파일)이 app/ 폴더에 있을 때만 Firebase 설정을 켠다.
// 파일이 없으면 기존처럼 웹·Expo Go 모의 시험만 된다.
const fs = require('node:fs');
const path = require('node:path');

module.exports = ({ config }) => {
  const hasFirebase = fs.existsSync(path.join(__dirname, 'google-services.json'));
  const plugins = [...(config.plugins ?? []), 'expo-dev-client'];
  if (hasFirebase) plugins.push('@react-native-firebase/app', '@react-native-firebase/messaging');
  return {
    ...config,
    scheme: 'viewops-guardian',
    android: {
      ...config.android,
      ...(hasFirebase ? { googleServicesFile: './google-services.json' } : {}),
      permissions: [...new Set([...(config.android?.permissions ?? []), 'android.permission.POST_NOTIFICATIONS', 'android.permission.VIBRATE'])],
    },
    plugins,
  };
};
