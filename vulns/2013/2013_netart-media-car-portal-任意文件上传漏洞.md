---
title: NetArt Media Car Portal 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: NetArt Media Car Portal
published: '2013-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wJWRXOaeP6Nlmdd6hC47rAs6DSn5IsdrWi27RT9_sbXyIHwHyx2t_TIG1PSGL6LdkRo7CWysaBkKUJMQSbFofYSHYMNevG5srsdP
references:
- http://zone.ci/vulns/ys/310945.html
- https://access.redhat.com/security/cve/cve-2012-6509
- https://www.exploit-db.com/exploits/18801
- https://github.com/advisories/GHSA-54v6-qx46-f6g6
- https://cve.imfht.com/detail/CVE-2012-6509?lang=en
- https://www.threatquarters.com/cves/CVE-2012-6509
- https://zone.ci/e/tags/index.php?page=2&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
---

# NetArt Media Car Portal 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wJWRXOaeP6Nlmdd6hC47rAs6DSn5IsdrWi27RT9_sbXyIHwHyx2t_TIG1PSGL6LdkRo7CWysaBkKUJMQSbFofYSHYMNevG5srsdP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：NetArt Media Car Portal
- **收录日期**：2013-01-24
- **PoC 状态**：Not yet public

## 描述

NetArt Media Car Portal是一款基于WEB的应用程序。 NetArt Media Car Portal 3.0版本中存在不受限制上传任意文件漏洞。通过上传带有两个扩展名的文件（如 .php%00.jpg），远程攻击者利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/vulns/ys/310945.html
- https://access.redhat.com/security/cve/cve-2012-6509
- https://www.exploit-db.com/exploits/18801
- https://github.com/advisories/GHSA-54v6-qx46-f6g6
- https://cve.imfht.com/detail/CVE-2012-6509?lang=en
- https://www.threatquarters.com/cves/CVE-2012-6509
- https://zone.ci/e/tags/index.php?page=2&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
