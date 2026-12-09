---
title: 灵当CRM uploadfile 任意文件写入漏洞
cve: ''
severity: 严重
type: 文件写入
vendor: 灵当
product: 灵当CRM
published: '2024-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n250gg3XddxcOUjG9GGQSE8cbGkbhsYPGAbnj9nbWxTo9uN9daVTvQbp6QudkpRMwbI3d-5HBeYv5ytw9Iiu1nEG20RkFLx4
references: []
---

# 灵当CRM uploadfile 任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n250gg3XddxcOUjG9GGQSE8cbGkbhsYPGAbnj9nbWxTo9uN9daVTvQbp6QudkpRMwbI3d-5HBeYv5ytw9Iiu1nEG20RkFLx4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件写入
- **影响产品**：灵当CRM
- **收录日期**：2024-08-21
- **PoC 状态**：Not yet public

## 描述

灵当CRM系统的 /crm/weixinmp/index.php 接口存在任意文件写入漏洞。攻击者可以通过发送特制的POST请求，利用该接口写入包含恶意代码的文件，并在服务器上执行该文件。由于缺乏对写入文件类型和路径的有效验证，攻击者能够上传并执行任意代码，从而控制服务器或进行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
