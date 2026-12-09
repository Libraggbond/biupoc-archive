---
title: SeedDMS ‘/op/op.AddFile2.php’任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: SeedDMS
published: '2014-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e1EIfcg2aCq1qZz0HA8elYDsd0xpFqwv03nIdfeF6v1d92o6kMYyQxrQ-8EfIwXtS15rlTGyUVHBnuR8gStAe3xcFsm3XzEfUNav2TcwRmFSlw
references:
- https://vulners.com/seebug/SSV:61859
- https://qkl.seebug.org/vuldb/ssvid-61859
- https://www.cvedetails.com/cve/CVE-2014-2278/
- https://nvd.nist.gov/vuln/detail/CVE-2014-2278
- https://vulners.com/cve/CVE-2014-2278
- https://avd.aquasec.com/nvd/2014/cve-2014-2278/
- https://www.threatquarters.com/cves/CVE-2014-2278
---

# SeedDMS ‘/op/op.AddFile2.php’任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e1EIfcg2aCq1qZz0HA8elYDsd0xpFqwv03nIdfeF6v1d92o6kMYyQxrQ-8EfIwXtS15rlTGyUVHBnuR8gStAe3xcFsm3XzEfUNav2TcwRmFSlw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：SeedDMS
- **收录日期**：2014-10-18
- **PoC 状态**：Not yet public

## 描述

SeedDMS（前称LetoDMS和MyDMS）是SeedDMS爱好者共同开发的一套基于PHP和MySql的开源文档管理系统。该系统主要用于存储和共享文档。 SeedDMS 4.3.4之前版本的op/op.AddFile2.php脚本中存在任意文件上传漏洞，该漏洞源于用户可使用‘fileId’参数控制脚本路径。远程攻击者可通过上传带有可执行扩展的文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/seebug/SSV:61859
- https://qkl.seebug.org/vuldb/ssvid-61859
- https://www.cvedetails.com/cve/CVE-2014-2278/
- https://nvd.nist.gov/vuln/detail/CVE-2014-2278
- https://vulners.com/cve/CVE-2014-2278
- https://avd.aquasec.com/nvd/2014/cve-2014-2278/
- https://www.threatquarters.com/cves/CVE-2014-2278
