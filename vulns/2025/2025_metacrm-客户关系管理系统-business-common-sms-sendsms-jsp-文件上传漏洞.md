---
title: MetaCRM 客户关系管理系统 /business/common/sms/sendsms.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025,AI
vendor: ''
product: MetaCRM
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xjuNg3xT5lM8IvLUBcoEKTPWpCSgXxp8d8DxizF3FTPNcMFttc5M49dTXCURa98hCMxKKCcYVaP6bWWqWAGog_xvXvaRCYtz9FzMk-4e9VnMtnfMjXjuAcaeIB80L_81sZWMwSKNmy4vpgaq
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.knowsafe.com/ti/info/0/998722
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://github.com/advisories/GHSA-6329-8qfc-vx95
- https://vuldb.com/vuln/316994
- https://mrxn.net/jswz/metasoft-business-sendsms-upload-rce.html
- https://cn-sec.com/archives/3909787.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-7880
- https://github.com/FightingLzn9/vul/blob/main/MetaCRM-Upload-7.md
- https://www.tenable.com/cve/CVE-2025-7877
---

# MetaCRM 客户关系管理系统 /business/common/sms/sendsms.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xjuNg3xT5lM8IvLUBcoEKTPWpCSgXxp8d8DxizF3FTPNcMFttc5M49dTXCURa98hCMxKKCcYVaP6bWWqWAGog_xvXvaRCYtz9FzMk-4e9VnMtnfMjXjuAcaeIB80L_81sZWMwSKNmy4vpgaq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025,AI
- **影响产品**：MetaCRM
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

MetaCRM 客户关系管理系统是一款用于企业客户关系管理的软件，提供客户信息管理、销售流程跟踪等功能。系统的 /business/common/sms/sendsms.jsp 接口存在文件上传漏洞，攻击者可利用该漏洞上传恶意文件，可能导致服务器被入侵或敏感数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.knowsafe.com/ti/info/0/998722
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://github.com/advisories/GHSA-6329-8qfc-vx95
- https://vuldb.com/vuln/316994
- https://mrxn.net/jswz/metasoft-business-sendsms-upload-rce.html
- https://cn-sec.com/archives/3909787.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-7880
- https://github.com/FightingLzn9/vul/blob/main/MetaCRM-Upload-7.md
- https://www.tenable.com/cve/CVE-2025-7877
