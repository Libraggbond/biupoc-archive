---
title: MetaCRM 客户关系管理系统 /business/common/importdata/sendfile.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025,AI
vendor: ''
product: MetaCRM
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ldEuUfMiX0YOpQR8EYjMAAKEhFhRqYCEzjizjhKrma8xGMQ7vPAIPEVUb2lYY1eklqWzfTtFskyvFqYBWWTpipRZlYNA06KBs4nFpE7Ks5ry_CxCfkpLuPR2M0-UOwWAef0KJO79xxhjU-MM4Hs82lB1bz7I
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://mrxn.net/jswz/metasoft-business-sendfile-upload-rce.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-7877
- https://vuldb.com/vuln/316991
- https://github.com/FightingLzn9/vul/blob/main/MetaCRM6-Upload-4.md
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://github.com/kk12-30/2025hvv
---

# MetaCRM 客户关系管理系统 /business/common/importdata/sendfile.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ldEuUfMiX0YOpQR8EYjMAAKEhFhRqYCEzjizjhKrma8xGMQ7vPAIPEVUb2lYY1eklqWzfTtFskyvFqYBWWTpipRZlYNA06KBs4nFpE7Ks5ry_CxCfkpLuPR2M0-UOwWAef0KJO79xxhjU-MM4Hs82lB1bz7I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025,AI
- **影响产品**：MetaCRM
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

MetaCRM 客户关系管理系统是一款用于企业客户关系管理的软件，旨在帮助企业优化客户关系并提高销售效率。MetaCRM 系统的 /business/common/importdata/sendfile.jsp 接口存在文件上传漏洞，攻击者可以利用该漏洞上传恶意文件，从而在服务器上执行任意代码，导致系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://mrxn.net/jswz/metasoft-business-sendfile-upload-rce.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-7877
- https://vuldb.com/vuln/316991
- https://github.com/FightingLzn9/vul/blob/main/MetaCRM6-Upload-4.md
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://github.com/kk12-30/2025hvv
