---
title: 福建科立讯通信指挥调度管理平台 /custom/zx/task/uploadfile.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 福建科立讯通信指挥调度管理平台
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B_yQKEL3n1MH0XdiqlHzQ4DANj1z8IgTKJIC0-H4XnjyERkI_LwDZhJBZHFl9ikoJ9JoI-1TD4i8NuORdJeLGTQnAM_7va4ZOG8wTsx8j8lvN6-5RMSQb1guZ2wJKgZvmfXriA4JVJ5w43N7_F5v6MbU7OWX3fdblYo
references:
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://cloud.tencent.com/developer/article/2440967
- https://blog.csdn.net/qq_44905116/article/details/135675773
- https://www.mhtsec.com/328/
- https://cn-sec.com/archives/3073455.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0RCE.md
- https://www.ddpoc.com/DVB-2024-6088.html
- https://cn-sec.com/archives/3332010.html
---

# 福建科立讯通信指挥调度管理平台 /custom/zx/task/uploadfile.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B_yQKEL3n1MH0XdiqlHzQ4DANj1z8IgTKJIC0-H4XnjyERkI_LwDZhJBZHFl9ikoJ9JoI-1TD4i8NuORdJeLGTQnAM_7va4ZOG8wTsx8j8lvN6-5RMSQb1guZ2wJKgZvmfXriA4JVJ5w43N7_F5v6MbU7OWX3fdblYo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：福建科立讯通信指挥调度管理平台
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度管理平台是一个专门针对通信行业的管理平台。该产品旨在提供高效的指挥调度和管理解决方案，以帮助通信运营商或相关机构实现更好的运营效率和服务质量。该平台提供强大的指挥调度功能，可以实时监控和管理通信网络设备、维护人员和工作任务等。用户可以通过该平台发送指令、调度人员、分配任务，并即时获取现场反馈和报告。福建科立讯通信有限公司指挥调度管理平台/custom/zx/task/uploadfile.php接口存在文件上传漏洞，未经身份认证的攻击者可通给该漏洞写入后门文件，可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://cloud.tencent.com/developer/article/2440967
- https://blog.csdn.net/qq_44905116/article/details/135675773
- https://www.mhtsec.com/328/
- https://cn-sec.com/archives/3073455.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0RCE.md
- https://www.ddpoc.com/DVB-2024-6088.html
- https://cn-sec.com/archives/3332010.html
