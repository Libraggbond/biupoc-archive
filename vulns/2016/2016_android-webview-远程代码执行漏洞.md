---
title: Android Webview 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Android Webview
published: '2016-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V28tmmSqqQkmkLzdJWcXqvB3m5YH3jzDMAHZ-jJZTJcj1fEg1Ax36kODXrsORH9aYPvVQvM0VUnCEqI7LxeYKwC1rA
references:
- https://blog.nsfocus.net/android-webview-remote-code-execution-vulnerability-analysis/
- https://bbs.kanxue.com/thread-270486.htm
- https://www.cnblogs.com/YenKoc/p/13589979.html
- https://blog.csdn.net/weekendboyxw/article/details/48175027
- https://www.secrss.com/articles/70042
- https://zhuanlan.zhihu.com/p/28107901
- https://juejin.cn/post/6844903482437156877
- https://github.com/codeegginterviewgroup/CodeEggDailyInterview/blob/master/Android%20%E8%BF%9B%E9%98%B6/78.Android%20WebView%20%E7%9A%84%E6%BC%8F%E6%B4%9E%E6%9C%89%E5%93%AA%E5%87%A0%E7%A7%8D.md
- https://security-kitchen.com/android/App%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E6%8A%80%E6%9C%AF/07%20%E5%BC%BA%E5%8C%96%E7%AF%87%20%EF%BC%88%E9%87%8D%E5%A4%A7%E6%BC%8F%E6%B4%9E%EF%BC%89/002%20Webview%E6%BC%8F%E6%B4%9E%E8%AF%A6%E8%A7%A3.html
- https://www.cnblogs.com/jhanzhou/p/17337887.html
- https://labs.withsecure.com/publications/webview-addjavascriptinterface-remote-code-execution
- https://blog.securelayer7.net/android-webview-vulnerabilities/
- https://devco.re/blog/2014/10/13/android-webview-left-shortcuts-for-hacker/
- https://cn-sec.com/archives/1484434.html
- https://labs.withsecure.com/advisories/webview-addjavascriptinterface-remote-code-execution
- https://www.rapid7.com/db/modules/exploit/android/browser/webview_addjavascriptinterface/
---

# Android Webview 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V28tmmSqqQkmkLzdJWcXqvB3m5YH3jzDMAHZ-jJZTJcj1fEg1Ax36kODXrsORH9aYPvVQvM0VUnCEqI7LxeYKwC1rA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Android Webview
- **收录日期**：2016-11-26
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。WebView是一个封装在Android SDK（软件开发工具包）中的组件，该组件用于在Android应用中嵌入一个浏览器来进行网页浏览。 Android中的Webview存在远程代码执行漏洞。攻击者可利用该漏洞在受影响的进程上下文中执行任意代码，也可能拒绝服务。以下版本受到影响：Android 5.0.2，5.1.1，6.0，6.0.1。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.nsfocus.net/android-webview-remote-code-execution-vulnerability-analysis/
- https://bbs.kanxue.com/thread-270486.htm
- https://www.cnblogs.com/YenKoc/p/13589979.html
- https://blog.csdn.net/weekendboyxw/article/details/48175027
- https://www.secrss.com/articles/70042
- https://zhuanlan.zhihu.com/p/28107901
- https://juejin.cn/post/6844903482437156877
- https://github.com/codeegginterviewgroup/CodeEggDailyInterview/blob/master/Android%20%E8%BF%9B%E9%98%B6/78.Android%20WebView%20%E7%9A%84%E6%BC%8F%E6%B4%9E%E6%9C%89%E5%93%AA%E5%87%A0%E7%A7%8D.md
- https://security-kitchen.com/android/App%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E6%8A%80%E6%9C%AF/07%20%E5%BC%BA%E5%8C%96%E7%AF%87%20%EF%BC%88%E9%87%8D%E5%A4%A7%E6%BC%8F%E6%B4%9E%EF%BC%89/002%20Webview%E6%BC%8F%E6%B4%9E%E8%AF%A6%E8%A7%A3.html
- https://www.cnblogs.com/jhanzhou/p/17337887.html
- https://labs.withsecure.com/publications/webview-addjavascriptinterface-remote-code-execution
- https://blog.securelayer7.net/android-webview-vulnerabilities/
- https://devco.re/blog/2014/10/13/android-webview-left-shortcuts-for-hacker/
- https://cn-sec.com/archives/1484434.html
- https://labs.withsecure.com/advisories/webview-addjavascriptinterface-remote-code-execution
- https://www.rapid7.com/db/modules/exploit/android/browser/webview_addjavascriptinterface/
