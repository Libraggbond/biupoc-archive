---
title: 同鑫T9eHR信息化管理系统 disconnect SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 同鑫T9eHR
published: '2025-05-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2tQ_CTn2QCEtIe0bFeD-CQSgYXRohfjh-TzZjxm9D1PB-dPB5DPeDdEgNwypBJcFUfMmqjilhIP4rmWknxm6661esmku3V2ebwsMHucwZBGf3o1_Nmk
references:
- https://cn-sec.com/archives/3117722.html
- https://www.ddpoc.com/DVB-2024-8078.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%90%8C%E9%91%ABeHR/%E5%90%8C%E9%91%ABeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetFlowDropDownListItems%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/plbplbp/loudong001/blob/main/%E5%90%8C%E9%91%ABeHR/%E5%90%8C%E9%91%ABeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetFlowDropDownListItems%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 同鑫T9eHR信息化管理系统 disconnect SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2tQ_CTn2QCEtIe0bFeD-CQSgYXRohfjh-TzZjxm9D1PB-dPB5DPeDdEgNwypBJcFUfMmqjilhIP4rmWknxm6661esmku3V2ebwsMHucwZBGf3o1_Nmk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：同鑫T9eHR
- **收录日期**：2025-05-26
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3117722.html
- https://www.ddpoc.com/DVB-2024-8078.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%90%8C%E9%91%ABeHR/%E5%90%8C%E9%91%ABeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetFlowDropDownListItems%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/plbplbp/loudong001/blob/main/%E5%90%8C%E9%91%ABeHR/%E5%90%8C%E9%91%ABeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetFlowDropDownListItems%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
