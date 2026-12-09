---
title: 顺景ERP管理系统 UploadInvtSpBuzPlanFile 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 顺景ERP
published: '2024-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fHmqSCeBQ9tCWt8ObjWUNlRElwWE6TuwjQeZPhqdPwNfHZLRWDqd3zxAw2U7NgvlAgBgSBMjhtz2MQzVPM1ro5qmwdij9tUabwi9YyOwanJOV6xAjW7zJYyGBGvSyZaVHA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUploadInvtSpBuzPlanFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8442.html
- https://cn-sec.com/archives/3413732.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUploadInvtSpFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- http://www.centersoft.com.cn/show-33-624.html
- https://cn-sec.com/archives/3155648.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2024-7970.html
---

# 顺景ERP管理系统 UploadInvtSpBuzPlanFile 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fHmqSCeBQ9tCWt8ObjWUNlRElwWE6TuwjQeZPhqdPwNfHZLRWDqd3zxAw2U7NgvlAgBgSBMjhtz2MQzVPM1ro5qmwdij9tUabwi9YyOwanJOV6xAjW7zJYyGBGvSyZaVHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：顺景ERP
- **收录日期**：2024-11-22
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUploadInvtSpBuzPlanFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8442.html
- https://cn-sec.com/archives/3413732.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUploadInvtSpFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- http://www.centersoft.com.cn/show-33-624.html
- https://cn-sec.com/archives/3155648.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2024-7970.html
