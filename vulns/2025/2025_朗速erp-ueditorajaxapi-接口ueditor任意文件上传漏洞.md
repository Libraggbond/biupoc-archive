---
title: 朗速ERP UEditorAjaxApi 接口UEditor任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 朗速ERP
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IDAxPY0-OfJJfaYoYKTEeC0Coo7CdK1DS7tAuVu9NQ2aVUutnNc8Dyg3r1n1NbjP_TWyC1O6VoudFfbs_J1KmcHp_B10CVf9qsTJKsd432Too1vb
references:
- https://www.secevery.com/toBugInfo?id=1875141283813310466
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UEditorAjaxApi.ashx%E5%AD%98%E5%9C%A8SSRF%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-1646
- https://www.cnblogs.com/0neOr2eR0/p/18710054
- https://github.com/adysec/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9FFileUploadApi.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/144821029
- https://www.ddpoc.com/DVB-2024-8656.html
- https://cn-sec.com/archives/3587675.html
---

# 朗速ERP UEditorAjaxApi 接口UEditor任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IDAxPY0-OfJJfaYoYKTEeC0Coo7CdK1DS7tAuVu9NQ2aVUutnNc8Dyg3r1n1NbjP_TWyC1O6VoudFfbs_J1KmcHp_B10CVf9qsTJKsd432Too1vb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：朗速ERP
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1875141283813310466
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UEditorAjaxApi.ashx%E5%AD%98%E5%9C%A8SSRF%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-1646
- https://www.cnblogs.com/0neOr2eR0/p/18710054
- https://github.com/adysec/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9FFileUploadApi.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/144821029
- https://www.ddpoc.com/DVB-2024-8656.html
- https://cn-sec.com/archives/3587675.html
