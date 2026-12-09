---
title: 电信网关 /bak_manager/upload_channels.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 电信
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gINsmRHj1E6tCJD5KjNsu34njhK1m8L3E-DfKrEWZIoarxzPZvUbC8u3zRq9eyAX8bnXQdYDXbl86_iasEWssmQ0fXp7m9MRzgobmoETxyQ3Ljq6gMjRMrq_Og
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0upload_channels.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8415.html
- https://cn-sec.com/archives/3423509.html
---

# 电信网关 /bak_manager/upload_channels.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gINsmRHj1E6tCJD5KjNsu34njhK1m8L3E-DfKrEWZIoarxzPZvUbC8u3zRq9eyAX8bnXQdYDXbl86_iasEWssmQ0fXp7m9MRzgobmoETxyQ3Ljq6gMjRMrq_Og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：电信
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

中国电信集团&nbsp;有限公司&nbsp;（英文名称“China&nbsp;Telecom”、简称“中国电信”）成立于2000年9月，是中国特大型国有通信企业、上海世博会全球合作伙伴。电信&nbsp;网关配置&nbsp;管理系统后台&nbsp;/bak_manager/upload_channels.php 接口存在文件上传漏洞，攻击者可以利用文件上传漏洞获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0upload_channels.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8415.html
- https://cn-sec.com/archives/3423509.html
