---
title: Gogs Git Endpoints 目录遍历漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: gogs
product: Gogs
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K4tZXkdUJBDYfBx6-_7S1CJuM6PsZ06WXHQvQNAXHY64BnZ3moV3WObVID_8j3lD002Yc7D8nJ9SWRlJSBU
references:
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:DIR:DIR-GOGS-GIT.html
- https://github.com/gogs/gogs/issues/7002
- https://www.ithome.com.tw/news/172793
- https://www.tenablecloud.cn/plugins/nessus/286268
- https://www.fortiguard.com/encyclopedia/ips/51705
- https://www.wiz.io/blog/wiz-research-gogs-cve-2025-8110-rce-exploit
- https://ridgesecurity.ai/blog/is-your-git-service-safe-how-a-gogs-path-traversal-vulnerability-enables-remote-code-execution-cve%E2%80%912025%E2%80%918110
- https://www.cgu.edu.tw/ic/Subject/Detail/74573?nodeId=12683
- https://www.knowsafe.com/ti/info/0/992033
- https://www.sentinelone.com/vulnerability-database/cve-2026-24135/
- https://github.com/gogs/gogs/security/advisories/GHSA-qf5v-rp47-55gg
---

# Gogs Git Endpoints 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K4tZXkdUJBDYfBx6-_7S1CJuM6PsZ06WXHQvQNAXHY64BnZ3moV3WObVID_8j3lD002Yc7D8nJ9SWRlJSBU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：Gogs
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Gogs 存在目录遍历漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:DIR:DIR-GOGS-GIT.html
- https://github.com/gogs/gogs/issues/7002
- https://www.ithome.com.tw/news/172793
- https://www.tenablecloud.cn/plugins/nessus/286268
- https://www.fortiguard.com/encyclopedia/ips/51705
- https://www.wiz.io/blog/wiz-research-gogs-cve-2025-8110-rce-exploit
- https://ridgesecurity.ai/blog/is-your-git-service-safe-how-a-gogs-path-traversal-vulnerability-enables-remote-code-execution-cve%E2%80%912025%E2%80%918110
- https://www.cgu.edu.tw/ic/Subject/Detail/74573?nodeId=12683
- https://www.knowsafe.com/ti/info/0/992033
- https://www.sentinelone.com/vulnerability-database/cve-2026-24135/
- https://github.com/gogs/gogs/security/advisories/GHSA-qf5v-rp47-55gg
