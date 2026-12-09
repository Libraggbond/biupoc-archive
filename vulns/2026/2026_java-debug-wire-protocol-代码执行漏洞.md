---
title: Java Debug Wire Protocol 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: Java Debug Wire Protocol
published: '2026-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Sy1-rtm1SJ1tfnA_b5DE5-xqQqkAi40wkpP-ntaNZ6kxfQbmdO98qvx40kmi8B2GP-UfdD6w42enXWZz_RSxHqUC3uQ
references:
- https://www.acunetix.com/vulnerabilities/web/java-debug-wire-protocol-remote-code-execution/
- https://www.invicti.com/web-application-vulnerabilities/java-debug-wire-protocol-remote-code-execution
- https://www.wiz.io/blog/exposed-jdwp-exploited-in-the-wild
- https://cn-sec.com/archives/2493474.html
- https://cn-sec.com/archives/794704.html
- https://stackoverflow.com/questions/36484932/java-debug-wire-protocol-remote-code-execution-vulnerability-joss
- https://www.exploit-db.com/papers/27179
- https://book.hacktricks.xyz/network-services-pentesting/pentesting-jdwp-java-debug-wire-protocol
- https://developer.aliyun.com/article/1160271
- https://sechub.in/view/2773471
- https://www.ijiandao.com/2b/baijia/335870.html
- https://www.csoonline.com/article/551337/paypal-patched-critical-remote-code-execution-flaw-four-days-after-hacker-reported-it.html
- https://gbhackers.com/hackers-exploit-java-debug-wire-protocol-servers/amp/
- https://foojay.io/today/psa-the-risks-of-remote-jdwp-debugging/
- https://github.com/IOActive/jdwp-shellifier
- https://ioactive.com/hacking-java-debug-wire-protocol-or-how/
---

# Java Debug Wire Protocol 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Sy1-rtm1SJ1tfnA_b5DE5-xqQqkAi40wkpP-ntaNZ6kxfQbmdO98qvx40kmi8B2GP-UfdD6w42enXWZz_RSxHqUC3uQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：Java Debug Wire Protocol
- **收录日期**：2026-08-07
- **PoC 状态**：Not yet public

## 描述

JDWP（Java Debug Wire Protocol）是 Java 平台用于支持远程调试的标准协议。该漏洞源于 Keycloak 服务器分发版本在启用调试模式（--debug &lt;port&gt;）时，不安全地将 JDWP 端口默认绑定到所有网络接口（0.0.0.0），将调试端口暴露给本地网络。JDWP 协议本身不具备认证或访问控制机制，任何能访问该端口的客户端均可连接并发起调试指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.acunetix.com/vulnerabilities/web/java-debug-wire-protocol-remote-code-execution/
- https://www.invicti.com/web-application-vulnerabilities/java-debug-wire-protocol-remote-code-execution
- https://www.wiz.io/blog/exposed-jdwp-exploited-in-the-wild
- https://cn-sec.com/archives/2493474.html
- https://cn-sec.com/archives/794704.html
- https://stackoverflow.com/questions/36484932/java-debug-wire-protocol-remote-code-execution-vulnerability-joss
- https://www.exploit-db.com/papers/27179
- https://book.hacktricks.xyz/network-services-pentesting/pentesting-jdwp-java-debug-wire-protocol
- https://developer.aliyun.com/article/1160271
- https://sechub.in/view/2773471
- https://www.ijiandao.com/2b/baijia/335870.html
- https://www.csoonline.com/article/551337/paypal-patched-critical-remote-code-execution-flaw-four-days-after-hacker-reported-it.html
- https://gbhackers.com/hackers-exploit-java-debug-wire-protocol-servers/amp/
- https://foojay.io/today/psa-the-risks-of-remote-jdwp-debugging/
- https://github.com/IOActive/jdwp-shellifier
- https://ioactive.com/hacking-java-debug-wire-protocol-or-how/
