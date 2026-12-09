---
title: Samsung Galaxy S5 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Samsung Galaxy S5
published: '2015-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tE9aHf0UwuJRaRuOiV2gy230uO1G0fwjeEbYClnvswxYrAvTYrCdbPJ0g3Pj_o21ySIjw1rNPlCVTgJoDSQ_lnXcvV8N
references:
- https://bbs.kanxue.com/thread-194859.htm
- https://www.51cto.com/article/458050.html
- https://www.nsfocus.net/vulndb/30350
- https://www.rapid7.com/db/modules/exploit/android/browser/samsung_knox_smdm_url/
- https://blog.quarkslab.com/abusing-samsung-knox-to-remotely-install-a-malicious-application-story-of-a-half-patched-vulnerability.html
- https://www.exploit-db.com/exploits/35282
- https://app.opencve.io/cve/?product=galaxy_s5&vendor=samsung
- https://blog.quarkslab.com/remote-code-execution-as-system-user-on-android-5-samsung-devices-abusing-wificredservice-hotspot-20.html
- https://www.zerodayinitiative.com/advisories/ZDI-15-256/
- https://www.hkcert.org/tc/security-bulletin/samsung-phones-remote-code-execution-vulnerability
---

# Samsung Galaxy S5 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tE9aHf0UwuJRaRuOiV2gy230uO1G0fwjeEbYClnvswxYrAvTYrCdbPJ0g3Pj_o21ySIjw1rNPlCVTgJoDSQ_lnXcvV8N) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Samsung Galaxy S5
- **收录日期**：2015-07-06
- **PoC 状态**：Not yet public

## 描述

Samsung Galaxy S6是韩国三星（Samsung）公司发布的一款智能手机。 Samsung Galaxy S5的com.absolute.android.persistence.MethodSpec类中存在远程代码执行漏洞，该漏洞源于程序没有正确限制加载的类的来源。远程攻击者可借助特制的Parcelable对象利用该漏洞以系统用户权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.kanxue.com/thread-194859.htm
- https://www.51cto.com/article/458050.html
- https://www.nsfocus.net/vulndb/30350
- https://www.rapid7.com/db/modules/exploit/android/browser/samsung_knox_smdm_url/
- https://blog.quarkslab.com/abusing-samsung-knox-to-remotely-install-a-malicious-application-story-of-a-half-patched-vulnerability.html
- https://www.exploit-db.com/exploits/35282
- https://app.opencve.io/cve/?product=galaxy_s5&vendor=samsung
- https://blog.quarkslab.com/remote-code-execution-as-system-user-on-android-5-samsung-devices-abusing-wificredservice-hotspot-20.html
- https://www.zerodayinitiative.com/advisories/ZDI-15-256/
- https://www.hkcert.org/tc/security-bulletin/samsung-phones-remote-code-execution-vulnerability
