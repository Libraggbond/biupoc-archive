---
title: 万户OA /defaultroot/govezoffice/custom_documentmanager/smartUpload.jsp 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,两高一弱2025
vendor: 万户
product: 万户OA
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bmld_PfYTBevNy9rGKQjDoScio3P8GwNkXuNN793FQnZHvPeefD0oV8e9QgcBEH3httzjXJOsxtHbcu6D5DY3jrNn_n68beEjggpY0CX25SyV65cEQZQIkVJmGPZOvi0CwiBxpoL0saXxQnmvf3YPBa5LgaBuQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-smartUpload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1276891.html
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
- https://cn-sec.com/archives/17049.html
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-064324
- https://qkl.seebug.org/vuldb/ssvid-89504
- https://www.ddpoc.com/DVB-2024-6862.html
---

# 万户OA /defaultroot/govezoffice/custom_documentmanager/smartUpload.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bmld_PfYTBevNy9rGKQjDoScio3P8GwNkXuNN793FQnZHvPeefD0oV8e9QgcBEH3httzjXJOsxtHbcu6D5DY3jrNn_n68beEjggpY0CX25SyV65cEQZQIkVJmGPZOvi0CwiBxpoL0saXxQnmvf3YPBa5LgaBuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,两高一弱2025
- **影响产品**：万户OA
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

万户OA是一款广泛应用于企业办公的管理系统。该漏洞存在于文件上传功能中，攻击者可以通过上传特制的文件（如JSP文件），在服务器上执行恶意代码，进而可能导致敏感信息泄露、数据篡改或服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-smartUpload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1276891.html
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
- https://cn-sec.com/archives/17049.html
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-064324
- https://qkl.seebug.org/vuldb/ssvid-89504
- https://www.ddpoc.com/DVB-2024-6862.html
