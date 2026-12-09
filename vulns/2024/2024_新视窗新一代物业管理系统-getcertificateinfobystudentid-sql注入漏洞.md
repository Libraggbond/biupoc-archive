---
title: 新视窗新一代物业管理系统 GetCertificateInfoByStudentId SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 新视窗新一代物业管理系统
published: '2024-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/10uC96f0nk0tvm2057HNiPMsMNaM6BoFYCux4PrNWaT3eoIDkc57d2CoQnondP0_yQtMDZUzK2K6t3l5_lWbsAy4mrjZrn22QkLcMIaBB8AX9ezDKc6ubofUSyypKEH-R-iOC8Qq7A593BSzdw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7256.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/gitblog_00616/article/details/142122814
---

# 新视窗新一代物业管理系统 GetCertificateInfoByStudentId SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/10uC96f0nk0tvm2057HNiPMsMNaM6BoFYCux4PrNWaT3eoIDkc57d2CoQnondP0_yQtMDZUzK2K6t3l5_lWbsAy4mrjZrn22QkLcMIaBB8AX9ezDKc6ubofUSyypKEH-R-iOC8Qq7A593BSzdw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：新视窗新一代物业管理系统
- **收录日期**：2024-06-18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7256.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E8%A7%86%E7%AA%97%E6%96%B0%E4%B8%80%E4%BB%A3%E7%89%A9%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCertificateInfoByStudentId%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/gitblog_00616/article/details/142122814
