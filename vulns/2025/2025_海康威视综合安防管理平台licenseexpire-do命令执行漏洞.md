---
title: 海康威视综合安防管理平台licenseExpire.do命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2025-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GMMxKejhISTUWQHS5C1KI-jkuZRXiBAtEarS4bA8qWNEr0ZQg013gUlVpDUat3dOBrxcRqFfmlt5KG67JlNI1jXCqOO66tYCQlH0vgHD2AXAgNb3ITTl-0wvJCsu4GOsTg
references:
- https://github.com/hackoadmin/POC2/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3010633.html
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- http://www.wwlib.cn/index.php/artread/artid/11811.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://cn-sec.com/archives/3026523.html
- https://github.com/MinggongKs/Hikvision
---

# 海康威视综合安防管理平台licenseExpire.do命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GMMxKejhISTUWQHS5C1KI-jkuZRXiBAtEarS4bA8qWNEr0ZQg013gUlVpDUat3dOBrxcRqFfmlt5KG67JlNI1jXCqOO66tYCQlH0vgHD2AXAgNb3ITTl-0wvJCsu4GOsTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2025-09-02
- **PoC 状态**：Not yet public

## 描述

海康威视综合安防管理平台 /portal/cas/login/ajax/licenseExpire.do存在远程命令执行漏洞，未经身份验证的远程攻击者可通过该漏洞在服务器端任意执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3010633.html
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- http://www.wwlib.cn/index.php/artread/artid/11811.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://cn-sec.com/archives/3026523.html
- https://github.com/MinggongKs/Hikvision
