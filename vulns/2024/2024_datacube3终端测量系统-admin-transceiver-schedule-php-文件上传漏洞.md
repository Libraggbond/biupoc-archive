---
title: DataCube3终端测量系统 /admin/transceiver_schedule.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: DataCube3
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DWfn5DvSR1_YEm7GMqYj3qhFZ_mlsNrY6iFAYgz-lJ01NrJ1pnLjKFCjnLbCOc6IgnfPGYRj9TLBewG92TN1VouWmX8u1rvHnPckaTfOzeUjU3FnGb3oA7qo8TvWPb69XqzTs_CaB2HE
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-34854
- https://github.com/Yang-Nankai/Vulnerabilities/blob/main/DataCube3%20Shell%20Code%20Injection.md
- https://www.exploit-db.com/exploits/51868
- https://www.cybersecurity-help.cz/vdb/SB2024060415
- https://osv.dev/vulnerability/CVE-2024-34854
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/F%20logic%20DataCube3/F-logic_DataCube3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://feedly.com/cve/CVE-2024-34854
- https://attackerkb.com/topics/2OaeB5h9MR/cve-2024-34854
---

# DataCube3终端测量系统 /admin/transceiver_schedule.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DWfn5DvSR1_YEm7GMqYj3qhFZ_mlsNrY6iFAYgz-lJ01NrJ1pnLjKFCjnLbCOc6IgnfPGYRj9TLBewG92TN1VouWmX8u1rvHnPckaTfOzeUjU3FnGb3oA7qo8TvWPb69XqzTs_CaB2HE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：DataCube3
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

DataCube3终端测量系统是一款用于终端测量和数据管理的系统。其 /admin/transceiver_schedule.php 接口存在文件上传漏洞，攻击者可以利用该漏洞上传恶意文件，从而在系统中执行任意代码，导致系统被入侵或数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-34854
- https://github.com/Yang-Nankai/Vulnerabilities/blob/main/DataCube3%20Shell%20Code%20Injection.md
- https://www.exploit-db.com/exploits/51868
- https://www.cybersecurity-help.cz/vdb/SB2024060415
- https://osv.dev/vulnerability/CVE-2024-34854
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/F%20logic%20DataCube3/F-logic_DataCube3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://feedly.com/cve/CVE-2024-34854
- https://attackerkb.com/topics/2OaeB5h9MR/cve-2024-34854
