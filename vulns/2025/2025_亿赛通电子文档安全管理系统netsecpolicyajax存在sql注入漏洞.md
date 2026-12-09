---
title: 亿赛通电子文档安全管理系统NetSecPolicyAjax存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2025-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b10y-Y991x7i-4d9zWuMznjnrZbQhgrgmuCKDz1kXSG1b1F-7Mj6JI5PvRTlHZK3tjdwYKO1CQhVtZRZjH5mObTg_LUo7VtpT2TWb7WD4L9KpMx_X6MPQBZjHPB1Xy7rj4Sh6fKlwA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNetSecPolicyAjax%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8737.html
- https://cn-sec.com/archives/3622893.html
- https://cve.imfht.com/detail/CVE-2024-10133?lang=en
- https://github.com/ywe525/POC-2025
- https://cn-sec.com/archives/2452000.html
---

# 亿赛通电子文档安全管理系统NetSecPolicyAjax存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b10y-Y991x7i-4d9zWuMznjnrZbQhgrgmuCKDz1kXSG1b1F-7Mj6JI5PvRTlHZK3tjdwYKO1CQhVtZRZjH5mObTg_LUo7VtpT2TWb7WD4L9KpMx_X6MPQBZjHPB1Xy7rj4Sh6fKlwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2025-02-07
- **PoC 状态**：Not yet public

## 描述

亿某通电子文档安全管理系统NetSecPolicyAjax接口的id参数处对传入的数据没有预编译和充足的校验，导致该接口存在SQL注入漏洞，恶意攻击者可能通过该漏洞获取服务器信息或者直接获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNetSecPolicyAjax%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8737.html
- https://cn-sec.com/archives/3622893.html
- https://cve.imfht.com/detail/CVE-2024-10133?lang=en
- https://github.com/ywe525/POC-2025
- https://cn-sec.com/archives/2452000.html
