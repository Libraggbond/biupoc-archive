---
title: Sapido路由器 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Sapidorouter
published: '2023-08-19 23:11:19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TBo8XALHQnC0mjdcBsu7lleH_WPrJwLA7ebH5j4HPgb2ACe46jGLadc9gGu43usQFWYYEnZkcjmP8-qZ0WpSwBKAcg
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/Sapido-%E5%A4%9A%E6%AC%BE%E8%B7%AF%E7%94%B1%E5%99%A8-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://wiki.96.mk/IOT%E5%AE%89%E5%85%A8/Sapido/Sapido%E5%A4%9A%E6%AC%BE%E8%B7%AF%E7%94%B1%E5%99%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%26%E7%AA%81%E7%A0%B4/
- https://blog.csdn.net/qq_65379983/article/details/146715880
- https://www.iotsec-zone.com/article/489
- https://www.ddpoc.com/DVB-2021-2533.html
- https://blog.csdn.net/qq_36197704/article/details/115864338
- https://www.exploit-db.com/exploits/47031
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-51486
- https://cn-sec.com/archives/3897396.html
- https://github.com/smallpiggy/Sapido--rce
- https://cn-sec.com/archives/1420606.html
- https://www.cnblogs.com/hmesed/p/16249127.html
- https://cn-sec.com/archives/2709275.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-6559/
- https://nvd.nist.gov/vuln/detail/CVE-2025-6559
- https://www.vulncheck.com/advisories/sapido-rb-1732-remote-command-execution-via-formsyscmd
---

# Sapido路由器 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TBo8XALHQnC0mjdcBsu7lleH_WPrJwLA7ebH5j4HPgb2ACe46jGLadc9gGu43usQFWYYEnZkcjmP8-qZ0WpSwBKAcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Sapidorouter
- **收录日期**：2023-08-19 23:11:19
- **PoC 状态**：Not yet public

## 描述

Sapido多款路由器在未授权的情况下，导致任意访问者可以以Root权限执行命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/Sapido-%E5%A4%9A%E6%AC%BE%E8%B7%AF%E7%94%B1%E5%99%A8-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://wiki.96.mk/IOT%E5%AE%89%E5%85%A8/Sapido/Sapido%E5%A4%9A%E6%AC%BE%E8%B7%AF%E7%94%B1%E5%99%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%26%E7%AA%81%E7%A0%B4/
- https://blog.csdn.net/qq_65379983/article/details/146715880
- https://www.iotsec-zone.com/article/489
- https://www.ddpoc.com/DVB-2021-2533.html
- https://blog.csdn.net/qq_36197704/article/details/115864338
- https://www.exploit-db.com/exploits/47031
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-51486
- https://cn-sec.com/archives/3897396.html
- https://github.com/smallpiggy/Sapido--rce
- https://cn-sec.com/archives/1420606.html
- https://www.cnblogs.com/hmesed/p/16249127.html
- https://cn-sec.com/archives/2709275.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-6559/
- https://nvd.nist.gov/vuln/detail/CVE-2025-6559
- https://www.vulncheck.com/advisories/sapido-rb-1732-remote-command-execution-via-formsyscmd
