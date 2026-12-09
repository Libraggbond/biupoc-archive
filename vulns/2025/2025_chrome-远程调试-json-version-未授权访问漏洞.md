---
title: Chrome 远程调试 /json/version 未授权访问漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Chrome
published: '2025-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/02TUwdgDyCTeWYomazLdwnbc0DcXPfSoY3VX9JHpl8-6ryC46sWuPwPhp-Q_QSJzMv6nFvglgWqd3SCGTxE6wFR3vhHHWLPVuvdqkAUDzPHPyQ
references:
- https://cn-sec.com/archives/1098484.html
- https://embracethered.com/blog/posts/2020/chrome-spy-remote-control/
- https://cloud.tencent.cn/developer/article/1620907
- https://infosecwriteups.com/local-privilege-escalation-by-leveraging-remote-debugging-protocol-features-pt-1-0550c5941cbf
- https://developer.chrome.com/blog/remote-debugging-port
- https://issues.chromium.org/issues/40063053
- https://www.canva.dev/blog/engineering/discovering-headroll-cve-2023-0704-in-chromium/
- https://swisskyrepo.github.io/PayloadsAllTheThings/Headless%20Browser/
---

# Chrome 远程调试 /json/version 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/02TUwdgDyCTeWYomazLdwnbc0DcXPfSoY3VX9JHpl8-6ryC46sWuPwPhp-Q_QSJzMv6nFvglgWqd3SCGTxE6wFR3vhHHWLPVuvdqkAUDzPHPyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Chrome
- **收录日期**：2025-09-12
- **PoC 状态**：Not yet public

## 描述

/json/version接口泄露webSocket调试URL，攻击者无需认证即可访问返回包中的 webSocketDebuggerUrl，通过远程连接调试接口获取更多敏感数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/1098484.html
- https://embracethered.com/blog/posts/2020/chrome-spy-remote-control/
- https://cloud.tencent.cn/developer/article/1620907
- https://infosecwriteups.com/local-privilege-escalation-by-leveraging-remote-debugging-protocol-features-pt-1-0550c5941cbf
- https://developer.chrome.com/blog/remote-debugging-port
- https://issues.chromium.org/issues/40063053
- https://www.canva.dev/blog/engineering/discovering-headroll-cve-2023-0704-in-chromium/
- https://swisskyrepo.github.io/PayloadsAllTheThings/Headless%20Browser/
