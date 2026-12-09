---
title: Apache Struts2 远程代码执行漏洞（S2-035）
cve: ''
severity: 严重
type: 未授权访问
vendor: apache
product: Apache Struts2
published: '2016-10-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZnN7iaVT7tULJh7ucvrFBLXzCvaIgDjrxAGDYWktUagAVPbTnCDbPEi3wArkRi5TCpwZdrdOXGeCm5jAVSCPT4UKtFwRu-XHXtvsJKps
references:
- https://cwiki.apache.org/confluence/display/WW/S2-035
- https://zone.ci/aliyun/ali_nvd/160062.html
- https://www.tenable.com/plugins/nessus/91812
- https://www.rapid7.com/db/vulnerabilities/struts-cve-2016-4436/
- https://avd.aliyun.com/product?prod=struts&page=2
- https://github.com/sie504/struts-s2-xxx
---

# Apache Struts2 远程代码执行漏洞（S2-035）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZnN7iaVT7tULJh7ucvrFBLXzCvaIgDjrxAGDYWktUagAVPbTnCDbPEi3wArkRi5TCpwZdrdOXGeCm5jAVSCPT4UKtFwRu-XHXtvsJKps) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Apache Struts2
- **收录日期**：2016-10-03
- **PoC 状态**：Not yet public

## 描述

Apache Struts 2.3.20版本至2.3.28.1中存在远程代码执行漏洞。攻击者可借助特制的输入利用该漏洞生成恶意的负载，实施攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cwiki.apache.org/confluence/display/WW/S2-035
- https://zone.ci/aliyun/ali_nvd/160062.html
- https://www.tenable.com/plugins/nessus/91812
- https://www.rapid7.com/db/vulnerabilities/struts-cve-2016-4436/
- https://avd.aliyun.com/product?prod=struts&page=2
- https://github.com/sie504/struts-s2-xxx
