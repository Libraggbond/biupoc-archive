---
title: 浙大恩特客户资源管理系统 /entsoft/EmailMarketingAction.emrser;.js SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱2025,盲注
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HadxvXkixmk0cjZkkQkn0tXKsvCKnjbv6DURBQih2MhQGkSL_vGoPRh5gvG0miX27cqsG91Tod5OMGj6-zoEwpU1poGfca0JKh-hTKvcUrP_YHpEEx0B4EsFvMwdAs-M2w5GtpKIowtExJlsfsca9SQMFmFFmL0I9w
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/229/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FQuotegask_editAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://cn-sec.com/archives/2224515.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-RegulatePriceAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/zkaqlaoniao/article/details/134831017
---

# 浙大恩特客户资源管理系统 /entsoft/EmailMarketingAction.emrser;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HadxvXkixmk0cjZkkQkn0tXKsvCKnjbv6DURBQih2MhQGkSL_vGoPRh5gvG0miX27cqsG91Tod5OMGj6-zoEwpU1poGfca0JKh-hTKvcUrP_YHpEEx0B4EsFvMwdAs-M2w5GtpKIowtExJlsfsca9SQMFmFFmL0I9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统是一款针对企业客户资源管理的软件产品。该系统旨在帮助企业高效地管理和利用客户资源，提升销售和市场营销的效果。该系统的 /entsoft/EmailMarketingAction.emrser;.js 接口存在 SQL 注入漏洞，攻击者可通过输入恶意 SQL 代码，突破系统原本设定的访问规则，未经授权访问、修改或删除数据库中的各类敏感信息，包括但不限于员工个人资料、企业核心业务数据等。这可能导致企业内部信息大面积泄露，影响业务流程的正常运转，甚至可能引发系统崩溃、权限被恶意提升等一系列严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/229/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FQuotegask_editAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://cn-sec.com/archives/2224515.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-RegulatePriceAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/zkaqlaoniao/article/details/134831017
