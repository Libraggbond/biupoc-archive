---
title: 数字通云平台智慧政务 PayslipUser sql注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 数字通云平台智慧政务
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/znczz5kmSXVcbBD7QFbSurP_bJ9OXuE-xINRzyMYGd-M61lrMLsIgmczNLnA0pVmYt6rhKkjUKkSOd9odYPKhwlTn2C_oiKI9d28S1uIrTftiQcXlg
references:
- https://cn-sec.com/archives/2978511.html
- https://ddpoc.com/DVB-2024-7466.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%95%B0%E5%AD%97%E9%80%9AOA/%E6%95%B0%E5%AD%97%E9%80%9AOA-%E6%99%BA%E6%85%A7%E6%94%BF%E5%8A%A1%E6%8E%A5%E5%8F%A3payslip%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815992270239997954
- https://cn-sec.com/archives/3023334.html
- https://cn-sec.com/archives/2999796.html
- https://cn-sec.com/archives/2993130.html
- https://blog.csdn.net/qq_41904294/article/month/2024/07/01
---

# 数字通云平台智慧政务 PayslipUser sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/znczz5kmSXVcbBD7QFbSurP_bJ9OXuE-xINRzyMYGd-M61lrMLsIgmczNLnA0pVmYt6rhKkjUKkSOd9odYPKhwlTn2C_oiKI9d28S1uIrTftiQcXlg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：数字通云平台智慧政务
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

数字通云平台智慧政务存在sql注入漏洞，该漏洞是由于对用户输入的 PayslipUser 参数数据验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2978511.html
- https://ddpoc.com/DVB-2024-7466.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%95%B0%E5%AD%97%E9%80%9AOA/%E6%95%B0%E5%AD%97%E9%80%9AOA-%E6%99%BA%E6%85%A7%E6%94%BF%E5%8A%A1%E6%8E%A5%E5%8F%A3payslip%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815992270239997954
- https://cn-sec.com/archives/3023334.html
- https://cn-sec.com/archives/2999796.html
- https://cn-sec.com/archives/2993130.html
- https://blog.csdn.net/qq_41904294/article/month/2024/07/01
