---
title: Joomla! Session反序列远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: joomla
product: Joomla
published: '2015-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Gbu-jqxTJt53rgy4XCovOgluxB7XSLuFprpbNI_lJSgELeY6hJZKvOxIT8FE7vXjL2XOkUUgKLbna4Yx1dd9Vt8FnNshsyA60sNr
references:
- https://www.leavesongs.com/PENETRATION/joomla-unserialize-code-execute-vulnerability.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-8562
- https://developer.joomla.org/security-centre/630-20151214-core-remote-code-execution-vulnerability.html
- https://github.com/vulhub/vulhub/blob/master/joomla/CVE-2015-8562/README.md
- http://joker-vip.github.io/2021/08/23/Joomla%203.4.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2015-8562%EF%BC%89/
- https://blog.sucuri.net/2015/12/joomla-remote-code-execution-the-details.html
- https://www.rapid7.com/db/modules/exploit/multi/http/joomla_http_header_rce/
- https://cloud.tencent.com/developer/article/1717680
- https://www.cnblogs.com/arrest/articles/17660026.html
- https://blog.cloudflare.com/the-joomla-unserialize-vulnerability/
---

# Joomla! Session反序列远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gbu-jqxTJt53rgy4XCovOgluxB7XSLuFprpbNI_lJSgELeY6hJZKvOxIT8FE7vXjL2XOkUUgKLbna4Yx1dd9Vt8FnNshsyA60sNr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Joomla
- **收录日期**：2015-12-17
- **PoC 状态**：Not yet public

## 描述

Joomla!是美国Open Source Matters团队开发的一套开源的内容管理系统(CMS)。该系统提供RSS馈送、网站搜索等功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.leavesongs.com/PENETRATION/joomla-unserialize-code-execute-vulnerability.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-8562
- https://developer.joomla.org/security-centre/630-20151214-core-remote-code-execution-vulnerability.html
- https://github.com/vulhub/vulhub/blob/master/joomla/CVE-2015-8562/README.md
- http://joker-vip.github.io/2021/08/23/Joomla%203.4.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2015-8562%EF%BC%89/
- https://blog.sucuri.net/2015/12/joomla-remote-code-execution-the-details.html
- https://www.rapid7.com/db/modules/exploit/multi/http/joomla_http_header_rce/
- https://cloud.tencent.com/developer/article/1717680
- https://www.cnblogs.com/arrest/articles/17660026.html
- https://blog.cloudflare.com/the-joomla-unserialize-vulnerability/
