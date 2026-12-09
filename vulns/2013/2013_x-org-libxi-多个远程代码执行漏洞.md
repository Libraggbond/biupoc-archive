---
title: X.Org libXi 多个远程代码执行漏洞
cve: ''
severity: 高危
type: 缓冲区溢出
vendor: ''
product: X.Org libXi
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zqL82yyOGsgYpiKLbHJd4vIQ3p7m7O9z_OZroaohUoSrtlipyqCRO0M5Yhstb0JM9E2zKtb5dytsDnJVBAe6pIuBv-Im
references:
- https://www.cvedetails.com/cve/CVE-2013-1998/
- https://www.tenable.com/plugins/nessus/79182
- https://avd.aliyun.com/detail?id=AVD-2013-1984
- https://zone.ci/aliyun/ali_nvd/202123.html
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://www.tenablecloud.cn/plugins/nessus/78411
- https://security.gentoo.org/glsa/201704-03
- https://www.securityweek.com/xorg-library-flaws-allow-privilege-escalation-dos-attacks/
- https://lwn.net/Articles/551860/
---

# X.Org libXi 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zqL82yyOGsgYpiKLbHJd4vIQ3p7m7O9z_OZroaohUoSrtlipyqCRO0M5Yhstb0JM9E2zKtb5dytsDnJVBAe6pIuBv-Im) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：缓冲区溢出
- **影响产品**：X.Org libXi
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libXi是X.Org基金会运作的一个X输入扩展库。 X.org libXi 1.7.1以及更早版本中存在多个缓冲区溢出漏洞。具有X servers权限的攻击者可通过向（1）XGetDeviceButtonMapping，（2） XIPassiveGrabDevice和（3）XQueryDeviceState函数发送特制的长度值或索引值，从而利用该漏洞导致拒绝服务（崩溃）亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cvedetails.com/cve/CVE-2013-1998/
- https://www.tenable.com/plugins/nessus/79182
- https://avd.aliyun.com/detail?id=AVD-2013-1984
- https://zone.ci/aliyun/ali_nvd/202123.html
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://www.tenablecloud.cn/plugins/nessus/78411
- https://security.gentoo.org/glsa/201704-03
- https://www.securityweek.com/xorg-library-flaws-allow-privilege-escalation-dos-attacks/
- https://lwn.net/Articles/551860/
