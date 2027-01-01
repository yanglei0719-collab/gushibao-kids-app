package com.gushibao.app;

import android.annotation.SuppressLint;
import android.content.Context;
import android.content.Intent;
import android.media.AudioManager;
import android.net.wifi.WifiManager;
import android.os.Build;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.view.WindowManager;
import android.webkit.ConsoleMessage;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.Toast;

import android.app.Activity;

/**
 * 古诗宝贝 APP 主界面。
 * 用 WebView 加载离线单文件 HTML（assets/gushibao.html），并通过 JavascriptInterface
 * 暴露"原生投屏"能力——这是网页做不到、而 APP 能做到的关键点。
 */
public class MainActivity extends Activity {

    private WebView web;
    private FrameLayout root;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        // 保持屏幕常亮（大屏播放/投屏时避免息屏）
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);

        root = new FrameLayout(this);
        web = new WebView(this);
        root.addView(web, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT));
        setContentView(root);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);          // 支持 localStorage
        s.setMediaPlaybackRequiresUserGesture(false); // 允许脚本播放音频
        s.setAllowFileAccess(true);
        s.setAllowContentAccess(true);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.LOLLIPOP) {
            s.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);
        }
        // 让 media 音量走"媒体音量"而非铃声音量
        setVolumeControlStream(AudioManager.STREAM_MUSIC);

        web.setWebViewClient(new WebViewClient());
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onConsoleMessage(ConsoleMessage cm) {
                return true;
            }
        });

        // 关键：暴露原生能力给网页
        web.addJavascriptInterface(new NativeBridge(this), "AndroidNative");

        web.loadUrl("file:///android_asset/gushibao.html");
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) {
            web.goBack();
        } else {
            super.onBackPressed();
        }
    }

    /**
     * 原生桥：提供给 JS 调用。
     * 有了它，网页里点一个按钮就能真正调起系统投屏/镜像，实现"一键投屏"。
     */
    public static class NativeBridge {
        private final MainActivity act;

        NativeBridge(MainActivity act) {
            this.act = act;
        }

        /** JS 通过 AndroidNative.isApp() 判断自己运行在 APP 里 */
        @JavascriptInterface
        public boolean isApp() {
            return true;
        }

        /**
         * 一键投屏（真·自动）：
         * 优先尝试各家系统的无线投屏设置页 / 投屏快捷入口；
         * 依次尝试，命中即跳转（这些页面里系统会自动开始搜索电视设备）。
         */
        @JavascriptInterface
        public void castScreen() {
            act.runOnUiThread(() -> {
                String[][] targets = new String[][]{
                        // 通用"无线显示/投屏"设置（AOSP / 多数国产 ROM 都用这个 Action）
                        {"android.settings.WIFI_DISPLAY_SETTINGS", null},
                        {"android.settings.CAST_SETTINGS", null},
                        {"com.android.settings.Settings$WifiDisplaySettingsActivity", "com.android.settings"},
                };
                for (String[] t : targets) {
                    try {
                        Intent i = new Intent(t[0]);
                        if (t[1] != null) i.setClassName(t[1], t[0]);
                        i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                        act.startActivity(i);
                        return;
                    } catch (Exception ignored) {
                    }
                }
                // 兜底：打开"更多连接"设置页，让用户手动进入投屏
                try {
                    Intent i = new Intent(Settings.ACTION_WIRELESS_SETTINGS);
                    i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                    act.startActivity(i);
                    Toast.makeText(act, "请在「更多连接」里选择「无线投屏」", Toast.LENGTH_LONG).show();
                } catch (Exception e) {
                    Toast.makeText(act, "本机未找到投屏入口，请从下拉菜单打开「无线投屏」",
                            Toast.LENGTH_LONG).show();
                }
            });
        }

        /** 提示气泡（原生 Toast），比网页提示更醒目 */
        @JavascriptInterface
        public void toast(final String msg) {
            act.runOnUiThread(() ->
                    Toast.makeText(act, msg, Toast.LENGTH_SHORT).show());
        }
    }
}
