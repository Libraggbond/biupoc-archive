---
title: ZOHO ManageEngine OpManager 任意文件上传漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Gin
published: '2014-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0eX0Nf99uOsaSP0H3Vuv4dF4g0zwSWaPvBn3qTK_UVLs-TVgQfamOWjWKeB0PEj8V7NL214buw6STKZb56DMC2LCV8bcF8nqr_I
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-06532
- https://www.h3c.com/cn/d_201810/1119361_30003_0.htm
- https://avd.aliyun.com/detail?id=AVD-2017-11561
- https://seclists.org/fulldisclosure/2018/Oct/42
- https://www.fortiguard.com/encyclopedia/ips/47090
- https://www.rapid7.com/db/modules/exploit/multi/http/opmanager_socialit_file_upload/
- https://www.exploit-db.com/exploits/34867
- https://seclists.org/fulldisclosure/2014/Sep/110
- https://www.manageengine.com/itom/advisory/cve-2024-5466.html
- https://pitstop.manageengine.com/portal/en/kb/articles/vulnerabilities-in-opmanager-12-0
---

# ZOHO ManageEngine OpManager 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0eX0Nf99uOsaSP0H3Vuv4dF4g0zwSWaPvBn3qTK_UVLs-TVgQfamOWjWKeB0PEj8V7NL214buw6STKZb56DMC2LCV8bcF8nqr_I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Gin
- **收录日期**：2014-12-05
- **PoC 状态**：Not yet public

## 描述

ZOHO ManageEngine OpManager 11.4及之前版本的FileCollector servlet中存在目录遍历漏洞。远程攻击者可借助‘FILENAME’参数中的目录遍历字符‘..’利用该漏洞写入和执行任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2014-06532
- https://www.h3c.com/cn/d_201810/1119361_30003_0.htm
- https://avd.aliyun.com/detail?id=AVD-2017-11561
- https://seclists.org/fulldisclosure/2018/Oct/42
- https://www.fortiguard.com/encyclopedia/ips/47090
- https://www.rapid7.com/db/modules/exploit/multi/http/opmanager_socialit_file_upload/
- https://www.exploit-db.com/exploits/34867
- https://seclists.org/fulldisclosure/2014/Sep/110
- https://www.manageengine.com/itom/advisory/cve-2024-5466.html
- https://pitstop.manageengine.com/portal/en/kb/articles/vulnerabilities-in-opmanager-12-0
