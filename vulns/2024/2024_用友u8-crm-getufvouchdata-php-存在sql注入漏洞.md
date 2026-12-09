---
title: 用友U8 CRM getufvouchdata.php 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fVmRWeN-xMghrZpLXfwqhKPrpl3X5ii-4ZJQyfMKhdlIDfxyQkKSnNXzZkrYUwidQQ9v-TM9ZZhVYmsw0Og9NEp5O97BXWcHLZQprRP38ks
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8496.html
- https://blog.csdn.net/xc_214/article/details/144052000
- https://cn-sec.com/archives/3486768.html
---

# 用友U8 CRM getufvouchdata.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fVmRWeN-xMghrZpLXfwqhKPrpl3X5ii-4ZJQyfMKhdlIDfxyQkKSnNXzZkrYUwidQQ9v-TM9ZZhVYmsw0Og9NEp5O97BXWcHLZQprRP38ks) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-11-22
- **PoC 状态**：Not yet public

## 描述

用友 U8 CRM客户关系管理系统 getufvouchdata.php文件存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句，调用xp_cmdshell写入后门文件，执行任意代码，从而获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8496.html
- https://blog.csdn.net/xc_214/article/details/144052000
- https://cn-sec.com/archives/3486768.html
