import { registerRootComponent } from 'expo';

import App from './App';
import { getNativePush } from './src/notifications/runtime';

// 앱이 꺼져 있거나 뒤에 있을 때 받는 푸시 처리기는 화면보다 먼저, 컴포넌트 밖에서 등록해야 한다.
// Expo Go·웹에서는 getNativePush()가 null이라 건너뛴다.
getNativePush()?.registerBackgroundHandlers();

// registerRootComponent calls AppRegistry.registerComponent('main', () => App);
// It also ensures that whether you load the app in Expo Go or in a native build,
// the environment is set up appropriately
registerRootComponent(App);
