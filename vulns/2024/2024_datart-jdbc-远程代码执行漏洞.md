---
title: Datart JDBC 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: datart
product: Datart
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H8A9251J8jTLIDl67mpTMXuuPMpCJVFzlKJnk3aHBDBpKAV4X50ApanTfXjx7aexs-z1tzFW524MTq9awRtu
references:
- https://www.secevery.com/toBugInfo?id=1869629960631402497
- https://stack.chaitin.com/poc/detail/5029
- https://www.thehackerwire.com/datart-v1-0-0-rc-3-rce-via-jdbc-url-injection/
- https://cve.imfht.com/intel/469383?lang=en
- https://www.codeant.ai/vulnerability-database/cve-2025-70828
- https://www.sentinelone.com/vulnerability-database/cve-2025-70828/
- https://github.com/advisories/GHSA-pqpp-98pw-x43g
- https://www.sentinelone.com/vulnerability-database/cve-2025-56816/
---

# Datart JDBC 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H8A9251J8jTLIDl67mpTMXuuPMpCJVFzlKJnk3aHBDBpKAV4X50ApanTfXjx7aexs-z1tzFW524MTq9awRtu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Datart
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1869629960631402497
- https://stack.chaitin.com/poc/detail/5029
- https://www.thehackerwire.com/datart-v1-0-0-rc-3-rce-via-jdbc-url-injection/
- https://cve.imfht.com/intel/469383?lang=en
- https://www.codeant.ai/vulnerability-database/cve-2025-70828
- https://www.sentinelone.com/vulnerability-database/cve-2025-70828/
- https://github.com/advisories/GHSA-pqpp-98pw-x43g
- https://www.sentinelone.com/vulnerability-database/cve-2025-56816/
