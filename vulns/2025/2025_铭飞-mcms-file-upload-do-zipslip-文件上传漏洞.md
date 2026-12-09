---
title: 铭飞-MCMS /file/upload.do zipslip 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: mingsoft
product: MCMS
published: '2025-02-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gWfdO2c5uM48x0-t8F5mY6893PBLnLkEkd4ajW9HoFHVK3ecVnskjeLK3eyCqDOywdBu1h3O6DJYw1ya0Qw0q1PM_BYn5bLIN61fawejUpdY
references:
- https://www.secevery.com/toBugInfo?id=1891395884031983618
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9EMCMS%E6%8E%A5%E5%8F%A3upload.do%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/mingSoft/MCMS/issues/I56AID
- https://github.com/ming-soft/MCMS/issues/95
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-46304
---

# 铭飞-MCMS /file/upload.do zipslip 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gWfdO2c5uM48x0-t8F5mY6893PBLnLkEkd4ajW9HoFHVK3ecVnskjeLK3eyCqDOywdBu1h3O6DJYw1ya0Qw0q1PM_BYn5bLIN61fawejUpdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：MCMS
- **收录日期**：2025-02-17
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1891395884031983618
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9EMCMS%E6%8E%A5%E5%8F%A3upload.do%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/mingSoft/MCMS/issues/I56AID
- https://github.com/ming-soft/MCMS/issues/95
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-46304
