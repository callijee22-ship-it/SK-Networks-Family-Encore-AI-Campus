# FCM 푸시 메시지 연동 구축 매뉴얼 (보호자 앱)

2026-12-17 · 류지예

> 공개하면서 팀원 이름은 맡은 역할로 바꿨습니다. 작성 당시의 계획과 상태를 그대로 담고 있습니다.

## 개요

이 문서를 끝까지 따라 하면 **테스트 푸시 1건이 Android 폰에 오고, 누르면 사건 상세 화면이 열린다.**

- 서버: FCM HTTP v1로 data-only 메시지를 보낸다.
- 앱 수신: `@react-native-firebase/messaging`이 받는다.
- 알림 표시: notifee API가 긴급 채널로 띄운다.
- 탭 처리: `eventId`로 사건 상세 화면에 들어간다. 화면 구성은 기획서 시안 3(긴급 알림 → 3D 모델링 뷰·원본 재생 → 피드백)을 따른다.

![푸시 한 건이 사건 화면까지 가는 길](그림/푸시_처리_흐름.png)

위 줄은 서버와 FCM이 메시지를 폰까지 보내는 구간이고, 아래 줄은 앱이 알림을 띄우고 탭을 받아 사건 화면으로 옮기는 구간이다.

### 용어 풀이

처음 보는 단어가 나오면 이 표를 본다.

| 용어 | 쉬운 뜻 |
| --- | --- |
| 푸시(push) 알림 | 앱을 열지 않아도 폰 위쪽에 뜨는 알림 |
| FCM | Firebase Cloud Messaging. 구글이 운영하는 "알림 우체국". 서버가 맡기면 폰까지 배달해 준다 |
| Firebase | FCM을 포함한 구글의 앱 개발 서비스 묶음. 이 문서에서는 FCM만 쓴다 |
| FCM 토큰 | 폰 한 대(앱 하나)의 "알림 받는 주소". 서버는 이 주소로 보낸다 |
| notifee | 받은 내용을 폰 알림 배너로 띄우고, 누른 것을 알려 주는 도구 |
| 채널 | 알림 종류별 설정 묶음(긴급·주의·일반). 소리·진동이 여기서 정해진다 |
| 딥링크(내부 링킹) | 알림을 누르면 앱 첫 화면이 아니라 특정 화면(사건 상세)으로 바로 가는 것 |
| eventId | 사건 번호. 어떤 사건 화면을 열지 정하는 값 |
| 포그라운드 / 백그라운드 / 종료 | 앱을 보고 있음 / 홈으로 나가 있음 / 최근 앱에서 쓸어서 닫음 |
| data-only 메시지 | 화면에 띄울 모양 없이 내용물만 보내는 방식. 앱이 직접 배너를 띄운다 |
| payload | 메시지 안에 담긴 내용물(사건 번호, 제목 등) |
| 서버 | 우리 팀이 운영하는 컴퓨터 프로그램. 위험을 감지하면 FCM에 알림을 맡긴다 |
| API | 앱과 서버가 정보를 주고받는 정해진 창구(주소와 형식) |
| 패키지 / 라이브러리 | 남이 만들어 둔 코드 묶음. `npm install`로 내려받아 쓴다 |
| 패키지 이름(앱 ID) | 앱의 고유 이름. 우리 앱은 `org.viewops.guardian.dev` |
| Expo / React Native | 자바스크립트로 폰 앱을 만드는 도구. 우리 앱의 바탕 |
| Expo Go | 코드를 바로 돌려 보는 공용 시험 앱. 푸시 수신은 안 된다 |
| 개발 빌드 | 우리 앱 전용으로 만든 시험용 앱. Expo Go 대신 이걸 폰에 깔다 |
| 네이티브 코드 | Android 자체 언어(Kotlin 등)로 쓴 부분. 이게 있으면 개발 빌드가 필요하다 |
| prebuild | `app.json` 설정을 보고 Android 프로젝트 폴더(`android/`)를 자동으로 만드는 명령 |
| config plugin | prebuild 때 설정을 자동으로 넣어 주는 도우미. 손으로 파일을 고치지 않아도 된다 |
| Gradle | Android 앱을 조립(빌드)하는 도구. 보통 직접 만질 일이 없다 |
| Headless JS | 화면을 띄우지 않고 뒤에서 앱 코드만 잠깐 실행하는 것 |
| 핸들러 / 리스너 | "이 일이 생기면 이 코드를 실행해"라고 걸어 두는 함수 |
| adb | 컴퓨터에서 USB로 연결한 Android 폰에 명령을 보내는 도구 |
| 서비스 계정 키 | 서버가 FCM에 "보낼 권한 있음"을 증명하는 비밀 파일. 비밀번호처럼 다룬다 |
| HTTP v1 | FCM에 알림을 맡길 때 쓰는 현재 방식(요청 형식) |
| Git / 커밋 | 팀 코드 저장소와, 거기에 변경을 저장하는 것 |

### notifee 패키지는 `react-native-notify-kit`을 쓴다

- 원본 `@notifee/react-native`는 2024-12 이후 업데이트가 없고, 2026-04-07 저장소가 보관(archived)됐다.
- `react-native-notify-kit`은 notifee API를 그대로 유지하는 후속 포크다. Expo SDK 58·RN 0.88.1 빌드를 확인했다고 밝힌다.
- 코드 차이는 import 한 줄뿐이다: `import notifee from 'react-native-notify-kit'`

### 사용 버전 (2026-12-17 npm 기준)

| 패키지 | 버전 | 역할 |
| --- | --- | --- |
| expo | \~58.1.3 (현재 `app/` 기준) | 앱 런타임, prebuild |
| react-native | 0.88.2 | New Architecture |
| expo-dev-client | 58.0.23 | 개발 빌드 (Expo Go 대신) |
| @react-native-firebase/app | 27.2.0 | Firebase 초기화, `google-services.json` 연결 |
| @react-native-firebase/messaging | 27.2.0 | FCM 토큰, 메시지 수신 |
| react-native-notify-kit | 10.11.0 | notifee API: 채널, 알림 표시, 탭 이벤트 |
| firebase-admin (서버) | 14.7.0 | HTTP v1 발송 |

### 역할 나눔

| 단계 | 담당 | 이 문서 |
| --- | --- | --- |
| Firebase 프로젝트·Android 앱 등록 | 팀 공용 (소유자 미정) | 1단계 |
| 앱 수신·채널·알림 표시·딥링크 | 류지예 | 2\~7단계 |
| 기기 토큰 등록 API | 계정 서버 (앱 담당 팀원 확인 필요) | 3단계 |
| FCM 발송 서버 | 미정 | 8단계 |

### 키 파일 구분

| 파일 | 두는 곳 | 비고 |
| --- | --- | --- |
| `google-services.json` | 앱 (`app/` 폴더) | 앱용 공개 설정 |
| 서비스 계정 JSON | 서버에만 | 비공개 키. 앱·Git에 절대 넣지 않음 |

## 1단계. Firebase 프로젝트와 Android 앱 등록

**결과물:** `app/google-services.json` 파일 1개 (+ 서버 담당은 서비스 계정 JSON 1개)

### 할 일

1. [Firebase 콘솔](https://console.firebase.google.com/)에서 **프로젝트 추가**를 누른다.
2. 프로젝트 개요에서 **Android 아이콘(앱 추가)⁠**을 누른다.
3. 아래 표대로 입력하고 **앱 등록**을 누른다.
4. **google-services.json 다운로드** → `app/google-services.json`에 둔다.
5. 그 뒤의 Gradle 수정 안내는 **건너뛴다**. (2단계의 Expo plugin이 대신 한다)
6. 프로젝트 설정 → **Cloud Messaging** 탭에서 “FCM API (V1)”이 **사용 설정됨**인지 확인한다.
7. (서버 담당) 프로젝트 설정 → **서비스 계정** → **새 비공개 키 생성**. 파일은 서버에만 둔다.

| 입력 항목 | 값 |
| --- | --- |
| 프로젝트 이름 | `viewops-guardian` (예시) |
| Google 애널리틱스 | 꺼도 됨 |
| Android 패키지 이름 | `org.viewops.guardian.dev` (`app/app.json`의 `expo.android.package`와 똑같이) |
| 앱 닉네임 | 자유 |
| SHA-1 | 비워 둠 (FCM만 쓸 때) |

### 주의

- 패키지 이름이 한 글자라도 다르면, 토큰은 나와도 메시지가 오지 않는다.
- 팀 정식 패키지 이름이 정해지면 Firebase에 그 이름으로 앱을 하나 더 등록한다.
- Legacy API(서버 키)는 쓰지 않는다.
- 지금은 개인 Firebase 프로젝트로 검증하고, 팀 프로젝트가 생기면 `google-services.json`만 교체한다.
- `google-services.json`을 팀 저장소에 올릴지는 1W 회의에서 정한다. (공개 저장소면 제외)

`.gitignore`에 추가:

```
# Firebase 서버 자격 증명 (절대 커밋 금지)
*-firebase-adminsdk-*.json
service-account*.json
```

## 2단계. 패키지 설치와 Expo 설정

**결과물:** 폰에 설치된 개발 빌드 앱

- 세 라이브러리 모두 네이티브 코드라 **Expo Go에서는 돌지 않는다.**
- `expo-dev-client`로 개발 빌드를 만들어 설치한다.

### 할 일

1. 패키지 설치 (`app/` 폴더에서):

```bash
npx expo install expo-dev-client
npm install @react-native-firebase/app@27.2.0 @react-native-firebase/messaging@27.2.0 react-native-notify-kit@10.11.0
```

2. `app/app.json`에 Firebase 파일 경로, 알림 권한, 딥링크 scheme, plugin을 추가한다. 기존 항목은 그대로 두고 아래 키만 더한다.

```json
{
  "expo": {
    "scheme": "viewops-guardian",
    "android": {
      "package": "org.viewops.guardian.dev",
      "googleServicesFile": "./google-services.json",
      "permissions": ["android.permission.POST_NOTIFICATIONS", "android.permission.VIBRATE"]
    },
    "plugins": [
      "expo-dev-client",
      "@react-native-firebase/app",
      "@react-native-firebase/messaging"
    ]
  }
}
```

| plugin | 하는 일 |
| --- | --- |
| `@react-native-firebase/app` | `google-services.json` 복사, Gradle 설정. `googleServicesFile`이 없으면 오류 |
| `@react-native-firebase/messaging` | 메시지 수신 설정. 반드시 app plugin **뒤에** |
| `react-native-notify-kit` | Android는 plugin 불필요(설치만 하면 자동 연결됨). 알림 아이콘을 만들 때만 추가 |

3. 네이티브 프로젝트 생성과 빌드 (USB로 Android 폰 연결, 개발자 옵션의 USB 디버깅 켜기):

```bash
npx expo prebuild --platform android --clean
npx expo run:android
```

### 주의

- `android/` 폴더는 손으로 고치지 않는다. prebuild가 매번 다시 만든다.
- 설정 변경은 항상 `app.json`에서 한다.

| 바꾼 것 | 다시 할 명령 |
| --- | --- |
| JS·TS 코드만 | `npx expo start --dev-client` |
| 패키지, `app.json` | `npx expo prebuild --platform android --clean` → `npx expo run:android` |

## 3단계. 알림 권한과 FCM 토큰 등록

**결과물:** 알림 권한 허용 + 서버에 FCM 토큰 등록

흐름: 권한 요청 → 토큰 받기 → 서버 등록 → 토큰이 바뀌면 다시 등록

`src/notifications/registerPush.ts`:

```ts
import notifee, { AuthorizationStatus } from 'react-native-notify-kit';
import { getMessaging, getToken, onTokenRefresh } from '@react-native-firebase/messaging';
import { registerPushToken } from '../services/api'; // 계정 서버 API (앱 담당 팀원과 확정)

export async function setupPush(): Promise<() => void> {
  // 1) 권한: Android 13+ 에서 시스템 팝업이 뜨고, 12 이하는 바로 AUTHORIZED
  const settings = await notifee.requestPermission();
  if (settings.authorizationStatus === AuthorizationStatus.DENIED) {
    // 설정 화면 안내를 띄운다 (notifee.openNotificationSettings())
    return () => {};
  }

  // 2) 토큰
  const messaging = getMessaging();
  const token = await getToken(messaging);
  await registerPushToken({ token, platform: 'android' });

  // 3) 토큰 갱신 (앱 재설치, 데이터 삭제, 장기 미사용 등)
  return onTokenRefresh(messaging, async (newToken) => {
    await registerPushToken({ token: newToken, platform: 'android' });
  });
}
```

### 주의

- `setupPush()`는 **로그인 후**에 부른다. 로그아웃 때는 서버에서 토큰 연결을 해제한다.
- 토큰은 Expo 토큰이 아닌 **native FCM 토큰**이다. 서버는 이 값을 `message.token`에 넣는다.
- 토큰 등록 API는 아직 없다. 예시: `POST /devices/push-token { token, platform }` (앱 담당 팀원과 확정)
- 개발 중에는 토큰을 로그로 찍어 8단계 테스트에 쓴다. 채팅방·문서에는 공유하지 않는다.

* `getToken`은 RNFirebase 27에서 deprecated 표시가 있지만 정상 동작한다. Installation ID 방식(`register`)은 옵션을 켜야 하고 서버 발송 방식도 달라져서 이번에는 쓰지 않는다.

## 4단계. 알림 채널 (긴급·주의·정보)

**결과물:** 설정 → 앱 → 알림에 채널 3개가 보인다.

- Android 8 이상은 소리·진동·중요도를 **채널**이 정한다.
- 채널은 앱 시작 때와 백그라운드 핸들러에서 매번 만든다. 이미 있으면 아무 일도 일어나지 않는다.

| 채널 id | 이름 | 중요도 | 소리·진동 | 잠금화면 |
| --- | --- | --- | --- | --- |
| `emergency_v1` | 긴급 위험 알림 | HIGH (헤드업 배너) | 기본 소리 + 긴 진동 | 내용 일부 감춤(PRIVATE) |
| `warning_v1` | 주의 알림 | DEFAULT | 기본 소리 | PRIVATE |
| `info_v1` | 일반 알림 | LOW | 없음 | PRIVATE |

`src/notifications/channels.ts`:

```ts
import notifee, { AndroidImportance, AndroidVisibility } from 'react-native-notify-kit';

export const CHANNEL = {
  emergency: 'emergency_v1',
  warning: 'warning_v1',
  info: 'info_v1',
} as const;

export async function createChannels() {
  await notifee.createChannel({
    id: CHANNEL.emergency,
    name: '긴급 위험 알림',
    description: '낙상 등 즉시 확인이 필요한 사건',
    importance: AndroidImportance.HIGH,
    sound: 'default',
    vibration: true,
    vibrationPattern: [300, 700, 300, 700], // 짝수 개, 모두 양수(ms)
    visibility: AndroidVisibility.PRIVATE,
  });
  await notifee.createChannel({
    id: CHANNEL.warning,
    name: '주의 알림',
    importance: AndroidImportance.DEFAULT,
    sound: 'default',
  });
  await notifee.createChannel({
    id: CHANNEL.info,
    name: '일반 알림',
    importance: AndroidImportance.LOW,
  });
}
```

### 주의

- **채널 설정은 한 번 만들면 바꿀 수 없다.** 바꾸려면 `emergency_v2`처럼 새 id를 만들고 예전 것은 `deleteChannel`로 지운다.
- 사용자는 OS 설정에서 채널을 끌 수 있다. 앱이 켜질 때 `getChannel`로 확인하고, 꺼져 있으면 `openNotificationSettings`로 안내한다.
- "긴급은 끌 수 없음"(WBS 5.4.5)은 앱 안 설정 화면 기준이다. OS 차단까지 막을 수는 없다.
- 방해금지 무시(`bypassDnd`)는 사용자가 허용해야 동작한다. "무음에서도 울림"은 별도 검증 과제다.
- 전체 화면 알림은 Android 14부터 전화·알람 앱 위주라 쓰지 않는다.

## 5단계. 메시지 형식 (data payload 스키마)

**핵심:** `notification` 필드 없이 **`data`만** 보내고, `android.priority`는 **HIGH**.

- 이렇게 해야 앱이 꺼져 있어도 앱 코드가 깨어나 notifee로 알림을 띄운다.
- `notification` 필드를 넣으면 백그라운드에서 OS가 대신 그려, 우리 채널·탭 처리가 빠진다.

| 키 | 필수 | 예시 | 설명 |
| --- | --- | --- | --- |
| `type` | 예 | `risk_event` | 메시지 종류. 후속 갱신은 `risk_event_update` |
| `eventId` | 예 | `evt_20261217_0001` | 사건 ID. 딥링크와 중복 방지의 기준 |
| `severity` | 예 | `emergency` | `emergency` · `warning` · `info`. 채널을 고르는 값 |
| `occurredAt` | 예 | `2026-12-17T09:41:05+09:00` | 발생 시각, ISO 8601 |
| `title` | 예 | `거실에서 낙상 의심` | 알림 제목 |
| `body` | 예 | `지금 확인해 주세요` | 알림 본문. 개인정보·상세 위치 제외 |
| `version` | 예 | `1` | 같은 사건의 갱신 순번. 큰 값이 최신 |
| `sentAt` | 아니오 | `2026-12-17T09:41:06+09:00` | 서버 발송 시각. 지연 측정용 |

```json
{
  "type": "risk_event",
  "eventId": "evt_20261217_0001",
  "severity": "emergency",
  "occurredAt": "2026-12-17T09:41:05+09:00",
  "title": "거실에서 낙상 의심",
  "body": "지금 확인해 주세요",
  "version": "1",
  "sentAt": "2026-12-17T09:41:06+09:00"
}
```

### 규칙

- FCM `data`의 값은 **모두 문자열**이다. `version: 1`처럼 숫자를 넣으면 발송이 거부된다.
- 전체 크기는 4KB 이하. 영상, 3D 좌표, 키포인트는 넣지 않고 앱이 `eventId`로 API를 조회한다.
- `from`, `message_type`, `google.`·`gcm.`으로 시작하는 키는 예약어라 쓸 수 없다.
- 앱은 받은 데이터에 있는 URL을 열지 않는다. `eventId`만 검증해서 우리 사건 화면으로만 이동한다.
- 필드 이름은 스키마 담당(8.1)과 확정 전까지 제안안이다. 바뀌면 이 표와 `parsePush()` 한 곳만 고친다.

`src/notifications/payload.ts`:

```ts
export type Severity = 'emergency' | 'warning' | 'info';
export type RiskPush = { type: string; eventId: string; severity: Severity; occurredAt: string; title: string; body: string; version: number };

const EVENT_ID = /^[A-Za-z0-9_-]{1,64}$/;

export function parsePush(data?: Record<string, unknown>): RiskPush | null {
  if (!data) return null;
  const s = (k: string) => (typeof data[k] === 'string' ? (data[k] as string) : '');
  const eventId = s('eventId');
  const severity = s('severity') as Severity;
  if (!EVENT_ID.test(eventId)) return null;
  if (!['emergency', 'warning', 'info'].includes(severity)) return null;
  return {
    type: s('type'), eventId, severity,
    occurredAt: s('occurredAt'),
    title: s('title') || '위험 상황 알림',
    body: s('body') || '앱에서 확인해 주세요',
    version: Number(s('version')) || 1,
  };
}
```

## 6단계. 앱 상태별 수신과 알림 표시

**결과물:** 앱이 켜져 있든 꺼져 있든 긴급 알림이 뜬다.

- 수신 함수는 **두 곳**에 등록하고, 둘 다 `displayRiskNotification()`을 부른다.
- 백그라운드·종료용 핸들러는 **`index.ts`의 컴포넌트 밖**에 둔다. `useEffect` 안에 두면 종료 상태 메시지를 놓친다.

| 앱 상태 | 메시지를 받는 곳 | 알림을 누르면 |
| --- | --- | --- |
| 포그라운드 (화면을 보고 있음) | `onMessage` (App 안) | `onForegroundEvent`의 `PRESS` |
| 백그라운드·잠금 | `setBackgroundMessageHandler` (index.ts, Headless JS) | 앱이 앞으로 오며 `PRESS` 또는 `getInitialNotification()` |
| 종료(최근 앱에서 쓸어 내기) | `setBackgroundMessageHandler` (프로세스가 새로 뜨고 화면 없이 실행) | 앱이 새로 시작, `getInitialNotification()` |
| 설정에서 강제 중지 | 받지 못함 (Android 제약) | 사용자가 앱을 직접 다시 열어야 재개 |

`src/notifications/display.ts`:

```ts
import notifee, { AndroidImportance } from 'react-native-notify-kit';
import { CHANNEL, createChannels } from './channels';
import { RiskPush } from './payload';

export async function displayRiskNotification(p: RiskPush) {
  await createChannels(); // Headless 실행일 수 있으니 여기서도 보장
  await notifee.displayNotification({
    id: `event-${p.eventId}`, // 같은 사건은 새로 쌓지 않고 교체
    title: p.title,
    body: p.body,
    data: { eventId: p.eventId, severity: p.severity, version: String(p.version) },
    android: {
      channelId: CHANNEL[p.severity],
      importance: p.severity === 'emergency' ? AndroidImportance.HIGH : undefined,
      timestamp: Date.parse(p.occurredAt) || Date.now(),
      showTimestamp: true,
      pressAction: { id: 'open-event', launchActivity: 'default' },
    },
  });
}
```

앱 진입 파일 `app/index.ts` (현재 `registerRootComponent(App)`이 있는 파일):

```ts
import { registerRootComponent } from 'expo';
import { getMessaging, setBackgroundMessageHandler } from '@react-native-firebase/messaging';
import notifee, { EventType } from 'react-native-notify-kit';
import { parsePush } from './src/notifications/payload';
import { displayRiskNotification } from './src/notifications/display';
import { savePendingEvent } from './src/notifications/pendingEvent';
import App from './App';

// 백그라운드·종료 상태 FCM 수신 (화면 없이 실행됨: UI 상태를 바꾸지 말 것)
setBackgroundMessageHandler(getMessaging(), async (message) => {
  const push = parsePush(message.data);
  if (push) await displayRiskNotification(push);
});

// 백그라운드에서 알림 탭·삭제 이벤트 (화면 이동은 앱이 뜨면 7단계에서)
notifee.onBackgroundEvent(async ({ type, detail }) => {
  if (type === EventType.PRESS) {
    const id = detail.notification?.data?.eventId;
    if (typeof id === 'string') savePendingEvent(id);
  }
});

registerRootComponent(App);
```

포그라운드 수신 (App 최상위 또는 알림 전용 훅):

```ts
useEffect(() => {
  return onMessage(getMessaging(), async (message) => {
    const push = parsePush(message.data);
    if (!push) return;
    await displayRiskNotification(push); // 화면을 강제로 바꾸지 않고 배너만 띄움
    // 목록 캐시 갱신 (예: queryClient.invalidateQueries(['events']))
  });
}, []);
```

- 알림 id가 `event-{eventId}`라서 같은 사건을 다시 표시해도 알림이 늘지 않고 교체된다.
- 후속 갱신(`risk_event_update`)은 `version`이 더 클 때만 반영한다.

## 7단계. 알림 탭 → 사건 화면 내부 링킹

**결과물:** 알림을 누르면 어느 상태에서든 사건 상세 화면이 한 번 열린다.

| 탭이 들어오는 경로 | 언제 |
| --- | --- |
| `onForegroundEvent` PRESS | 앱이 켜져 있거나 앞으로 돌아옴 |
| `onBackgroundEvent` PRESS | 앱이 백그라운드에 있음 |
| `getInitialNotification()` | 알림을 눌러 앱이 새로 시작됨 |

세 경로 모두 하나의 `openEvent(eventId)`로 모은다.

**도착 화면 (기획서 기준 사건 상세)**

- 등급·발생 시각·설명 (설명은 나중에 갱신)
- 앞뒤 10초(20초)의 3D 모델링 뷰 ↔ 원본 영상 전환
- 피드백 버튼: 위험 · 오탐 · 판단 불가
- 119 신고는 이 화면에 넣지 않는다.

| 구분 | 값 |
| --- | --- |
| 앱 안 화면 경로(안) | `/events/[eventId]` |
| 외부 딥링크 | `viewops-guardian://events/{eventId}` (2단계 `scheme`) |

`src/notifications/pendingEvent.ts`:

```ts
// 화면 이동 준비 전에 들어온 탭을 잠시 보관한다
let pending: string | null = null;
const handled = new Set<string>();
let navigate: ((eventId: string) => void) | null = null;

export function savePendingEvent(eventId: string) {
  pending = eventId;
  flush();
}

export function setNavigator(fn: (eventId: string) => void) {
  navigate = fn;
  flush();
}

function flush() {
  if (!pending || !navigate) return;
  const id = pending;
  pending = null;
  navigate(id);
}

// 같은 탭이 PRESS와 getInitialNotification으로 두 번 오는 것을 막는다
export function openEventOnce(key: string, eventId: string) {
  if (handled.has(key)) return;
  handled.add(key);
  savePendingEvent(eventId);
}
```

App 최상위 훅 `src/notifications/useNotificationRouting.ts` (Expo Router 기준):

```ts
import { useEffect } from 'react';
import { router } from 'expo-router';
import notifee, { EventType } from 'react-native-notify-kit';
import { openEventOnce, setNavigator } from './pendingEvent';

const EVENT_ID = /^[A-Za-z0-9_-]{1,64}$/;

export function useNotificationRouting() {
  useEffect(() => {
    setNavigator((eventId) => {
      if (!EVENT_ID.test(eventId)) return; // 검증된 ID만 이동
      router.push({ pathname: '/events/[eventId]', params: { eventId } });
    });

    // 1) 알림을 눌러 앱이 새로 시작된 경우 (한 번만 꺼내짐)
    notifee.getInitialNotification().then((initial) => {
      const n = initial?.notification;
      const id = n?.data?.eventId;
      if (typeof id === 'string') openEventOnce(n?.id ?? id, id);
    });

    // 2) 앱이 켜져 있거나 앞으로 돌아온 뒤의 탭
    return notifee.onForegroundEvent(({ type, detail }) => {
      if (type !== EventType.PRESS) return;
      const n = detail.notification;
      const id = n?.data?.eventId;
      if (typeof id === 'string') openEventOnce(n?.id ?? id, id);
    });
  }, []);
}
```

- React Navigation을 쓰면 `router.push(...)` 자리에 `navigationRef.navigate('EventDetail', { eventId })`를 넣고, `navigationRef.isReady()` 이후에 `setNavigator`를 부른다. 화면 이동 라이브러리는 5.1.1 뼈대(앱 담당 팀원)를 따른다.
- 로그인이 안 된 상태에서 탭하면 `pending`에 남겨 두었다가 로그인 후에 `setNavigator`를 불러 이동한다.
- 사건 화면은 알림 데이터를 믿지 않고 `eventId`로 상세 API를 다시 조회한다. 20초 재생 자료는 알림보다 늦게 붙으므로(재생 후첨부), 준비 전이면 "재생 자료 준비 중"을 보여 주고 설명과 피드백 버튼은 먼저 쓸 수 있게 한다.
- RN 0.88.1에서 NotifyKit은 종료된 앱을 탭으로 다시 띄울 때 포그라운드 `PRESS`와 `getInitialNotification()`이 **둘 다** 올 수 있다고 관찰했다. 그래서 `openEventOnce`로 중복을 막는다.

## 8단계. 서버 발송 (FCM HTTP v1)

**결과물:** 명령 한 줄로 폰에 테스트 푸시 발송

| 항목 | 값 |
| --- | --- |
| 주소 | `POST https://fcm.googleapis.com/v1/projects/{프로젝트ID}/messages:send` |
| 인증 | 서비스 계정 키로 받은 액세스 토큰(구글이 내주는 1시간짜리 출입증, OAuth 2.0) |
| scope | `https://www.googleapis.com/auth/firebase.messaging` |
| Node 서버 | `firebase-admin`이 토큰 발급·재시도를 대신 함 |

### 방법 A. firebase-admin (테스트 스크립트 격)

`tools/push/send-test.mjs`:

```js
// 실행: GOOGLE_APPLICATION_CREDENTIALS=./service-account.json node tools/push/send-test.mjs <FCM토큰>
import { initializeApp, applicationDefault } from 'firebase-admin/app';
import { getMessaging } from 'firebase-admin/messaging';

initializeApp({ credential: applicationDefault() });

const token = process.argv[2];
const now = new Date().toISOString();

const id = await getMessaging().send({
  token,
  data: {
    type: 'risk_event',
    eventId: 'demo-001',
    severity: 'emergency',
    occurredAt: now,
    title: '거실에서 낙상 의심',
    body: '지금 확인해 주세요',
    version: '1',
    sentAt: now,
  },
  android: {
    priority: 'high', // data-only를 백그라운드·종료 상태에서 깨우려면 필수
    ttl: 10 * 60 * 1000, // 10분 지난 긴급 알림은 버림
    collapseKey: 'demo-001',
  },
});
console.log('FCM 접수 완료 (폰 수신과 별개):', id);
```

```bash
npm install firebase-admin@14.7.0
```

### 방법 B. HTTP v1 직접 호출 (다른 서버 언어용 참고)

```bash
ACCESS_TOKEN=$(gcloud auth print-access-token)   # 또는 서비스 계정으로 발급
curl -X POST \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  https://fcm.googleapis.com/v1/projects/$PROJECT_ID/messages:send \
  -d '{
    "message": {
      "token": "<FCM토큰>",
      "data": { "type": "risk_event", "eventId": "demo-001", "severity": "emergency",
                "occurredAt": "2026-12-17T09:41:05+09:00", "title": "거실에서 낙상 의심",
                "body": "지금 확인해 주세요", "version": "1" },
      "android": { "priority": "HIGH", "ttl": "600s", "collapse_key": "demo-001" }
    }
  }'
```

### 서버가 처리해야 할 응답

| 응답 | 뜻 | 처리 |
| --- | --- | --- |
| 200 + `name` | FCM이 접수함 (폰 수신 보장 아님) | 발송 시각 기록 |
| 404 `UNREGISTERED` | 앱 삭제 등으로 토큰 만료 | 서버에서 그 토큰 삭제 |
| 400 `INVALID_ARGUMENT` | 형식 오류 (숫자형 data 값, 잘못된 토큰 등) | 요청 수정, 재시도 금지 |
| 403 `SENDER_ID_MISMATCH` | 다른 Firebase 프로젝트의 토큰 | 앱의 google-services.json과 서비스 계정 프로젝트 확인 |
| 429 / 500 / 503 | 할당량 초과, 일시 장애 | 간격을 늘려 가며 재시도 (1초, 2초, 4초…) |

- 보호자가 여러 명이면 토큰마다 `send`하거나 `sendEach`로 한 번에 보낸다.
- 같은 사건 중복 발송은 서버가 막고, 앱도 같은 알림 id로 한 번 더 막는다.

## 9단계. 테스트 방법과 문제 해결

- 최종 기준은 **실제 Android 폰**이다. 에뮬레이터는 Google Play 이미지에서만 FCM이 된다.
- 기록은 "서버 접수 성공"과 "폰 수신·화면 표시 성공"을 따로 적는다.

### 순서대로 확인하기

- [ ] 링킹만 먼저: 푸시 없이 `adb shell am start -W -a android.intent.action.VIEW -d "viewops-guardian://events/demo-001"` → 사건 화면이 열리고 영상이 재생되는지
- [ ] 앱 로그에 FCM 토큰이 찍히는지, 권한 팝업에서 허용했는지
- [ ] 설정 → 앱 → 알림에 채널 3개(긴급·주의·일반)가 보이는지
- [ ] 포그라운드: `send-test.mjs` 실행 → 헤드업 배너, 보던 화면 유지 → 탭하면 사건 화면
- [ ] 백그라운드: 홈 버튼으로 나간 뒤 발송 → 알림 → 탭하면 사건 화면
- [ ] 잠금 화면: 화면을 끄고 발송 → 소리·진동, 잠금화면에 감춘 내용
- [ ] 종료: 최근 앱에서 쓸어 낸 뒤 발송 → 알림 → 탭하면 앱이 열리면서 바로 사건 화면 (사건 화면이 두 번 열리지 않는지)
- [ ] 같은 eventId로 두 번 발송 → 알림이 1개로 교체되는지
- [ ] 권한 거부, 긴급 채널 끄기 → 앱이 설정 안내를 띄우는지
- [ ] 설정에서 강제 중지 → 수신 안 됨을 확인하고 기록 (정상 동작)

로그 보기: `adb logcat | grep -iE "ReactNativeJS|FirebaseMessaging|NotifeeCore|Notifee"`

- Firebase 콘솔의 "테스트 메시지"는 `notification` 형식이라 토큰 확인에만 쓴다. 채널·탭 검증은 `send-test.mjs`로 한다.

### 자주 겪는 문제

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 앱이 켜지자마자 “native module not found” | Expo Go로 실행함 | `npx expo run:android`로 만든 개발 빌드 앱으로 실행 |
| prebuild에서 `googleServicesFile` 오류 | app.json에 경로 없음, 파일 위치 틀림 | `app/google-services.json` 확인 후 `prebuild --clean` |
| 포그라운드는 되는데 백그라운드·종료에서 안 옴 | `setBackgroundMessageHandler`를 컴포넌트 안에 둠, 또는 `priority: high` 빠짐 | index.ts에서 등록, 서버 우선순위 확인 |
| 알림은 오는데 소리·진동 없음 | 채널이 예전 설정으로 이미 만들어짐 | 채널 id를 `_v2`로 올리거나 앱 재설치 |
| 알림이 두 개씩 뜨고 모양이 다름 | 서버가 `notification` 필드를 함께 보냄 | data-only로 발송 |
| 발송 시 `SENDER_ID_MISMATCH` | 앱과 서버의 Firebase 프로젝트가 다름 | google-services.json과 서비스 계정을 같은 프로젝트에서 받기 |
| 삼성·샤오미 등에서 종료 상태 수신이 늦거나 없음 | 제조사 배터리 최적화 | 앱의 배터리 설정을 "제한 없음"으로 바꾸고 재시험, 기기별 결과 기록 |
| 알림 탭해도 목록 화면만 열림 | `getInitialNotification`을 네비게이션 준비 전에 처리 | `pendingEvent`에 저장하고 네비게이터 준비 후 이동 (7단계) |
| 알림 아이콘이 흰 네모 | 작은 아이콘이 투명 배경 PNG가 아님 | notify-kit plugin의 `android.icons`로 만들고 `smallIcon`에 이름 지정 |

### 아직 정해지지 않은 것

- FCM 발송 서버 담당자와 팀 공용 Firebase 프로젝트 소유자
- 기기 토큰 등록 API 경로·필드 (계정 서버)
- data 필드 이름 확정 (스키마 8.1)
- 화면 이동 라이브러리 (Expo Router 또는 React Navigation, 5.1.1)

### 참고 자료

- [react-native-notify-kit README (notifee 보관 사실, Expo·RN 호환, FCM 연동)](https://github.com/marcocrupi/react-native-notify-kit)
- [notify-kit Events 문서 (getInitialNotification, Android 탭 처리)](https://github.com/marcocrupi/react-native-notify-kit/blob/main/docs/react-native/events.mdx)
- [React Native Firebase Messaging 사용법 (Expo plugin, 백그라운드 핸들러, data-only 우선순위)](https://rnfirebase.io/messaging/usage)
- [Firebase: 앱 서버 발송 요청 작성 (HTTP v1)](https://firebase.google.com/docs/cloud-messaging/send-message)
- [Firebase: Android 메시지 수신](https://firebase.google.com/docs/cloud-messaging/android/receive-messages)
- [Android 알림 채널](https://developer.android.com/develop/ui/views/notifications/channels)
- 패키지 버전: npm registry 조회(2026-12-17), `@react-native-firebase/messaging` 27.2.0 패키지 소스의 deprecated 표기 확인
