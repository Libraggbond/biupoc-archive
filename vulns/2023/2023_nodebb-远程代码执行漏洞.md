---
title: NodeBB 远程代码执行漏洞
cve: ''
severity: 严重
type: 路径遍历
vendor: nodebb
product: NodeBB
published: '2023-07-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cRrDvgg3nT2cgMako4eyJyrLybT7doKzQuT5nDNE9KoC14f8lvsF2upuK-x0-3DCEY3VLIf6fOdtEQ
references:
- https://avd.aliyun.com/detail?id=AVD-2023-26045
- https://www.sonarsource.com/blog/nodebb-remote-code-execution-with-one-shot
- https://www.sentinelone.com/vulnerability-database/cve-2023-43187/
- https://github.com/advisories/GHSA-2h59-fhpr-vfx4
- https://cn-sec.com/archives/1917106.html
- https://securityonline.info/cve-2023-26045-nodebb-forum-software-remote-code-execution-flaw/
- https://github.com/NodeBB/NodeBB/security/advisories/GHSA-vh2g-6c4x-5hmp
- https://pentest-tools.com/vulnerabilities-exploits/nodebb-1186-rce-vulnerability_26318
- https://s4e.io/tools/nodebb-remote-code-execution-cve-2023-43187
- https://www.opensourceforu.com/2021/12/vulnerabilities-in-open-source-software-nodebb-could-lead-to-rce/
---

# NodeBB 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cRrDvgg3nT2cgMako4eyJyrLybT7doKzQuT5nDNE9KoC14f8lvsF2upuK-x0-3DCEY3VLIf6fOdtEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：路径遍历
- **影响产品**：NodeBB
- **收录日期**：2023-07-28
- **PoC 状态**：Not yet public

## 描述

NodeBB 是基于 Node.js 的开源论坛系统。受影响版本中由于使用对象解构赋值语法解析用户导出路径，并且未对导出路径进行过滤，攻击者可构造恶意请求，在目标服务器中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-26045
- https://www.sonarsource.com/blog/nodebb-remote-code-execution-with-one-shot
- https://www.sentinelone.com/vulnerability-database/cve-2023-43187/
- https://github.com/advisories/GHSA-2h59-fhpr-vfx4
- https://cn-sec.com/archives/1917106.html
- https://securityonline.info/cve-2023-26045-nodebb-forum-software-remote-code-execution-flaw/
- https://github.com/NodeBB/NodeBB/security/advisories/GHSA-vh2g-6c4x-5hmp
- https://pentest-tools.com/vulnerabilities-exploits/nodebb-1186-rce-vulnerability_26318
- https://s4e.io/tools/nodebb-remote-code-execution-cve-2023-43187
- https://www.opensourceforu.com/2021/12/vulnerabilities-in-open-source-software-nodebb-could-lead-to-rce/
