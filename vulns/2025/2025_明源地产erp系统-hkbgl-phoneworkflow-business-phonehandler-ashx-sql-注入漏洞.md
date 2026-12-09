---
title: 明源地产ERP系统 /Hkbgl/PhoneWorkflow/Business/PhoneHandler.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025
vendor: 明源云
product: 明源地产ERP系统
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JPE9C0TjsuIQ_A1NMuurXNGZiHl5GxfhcJO8uz9mGU9mlle5hQitKIceifeldhcJtiuMRH2aNphluiYlRczFHK0bJD5ekWtbOZi-BRy4nZcBboY4-xYr-NH2-JtOQTfVNSihFBcOM8fENPSHkg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E5%9C%B0%E4%BA%A7ERP%E6%8E%A5%E5%8F%A3Service.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/o5p6q/article/details/153865479
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90ERP%E5%AD%98%E5%9C%A8SQL%E6%97%B6%E9%97%B4%E7%9B%B2%E6%B3%A8.md
- https://www.cnblogs.com/0day-li/p/19007085
- https://www.ddpoc.com/DVB-2023-5280.html
- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/stone/article/details/153804252
- https://avd.aliyun.com/detail?id=AVD-2025-2358
---

# 明源地产ERP系统 /Hkbgl/PhoneWorkflow/Business/PhoneHandler.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JPE9C0TjsuIQ_A1NMuurXNGZiHl5GxfhcJO8uz9mGU9mlle5hQitKIceifeldhcJtiuMRH2aNphluiYlRczFHK0bJD5ekWtbOZi-BRy4nZcBboY4-xYr-NH2-JtOQTfVNSihFBcOM8fENPSHkg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025
- **影响产品**：明源地产ERP系统
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

明源地产ERP是一款专为房地产行业设计的企业资源规划（ERP）系统，旨在帮助房地产企业实现全面的信息化管理，提高运营效率和管理水平。该漏洞存在于WebService服务中，攻击者可以通过在X-Forwarded-For头中注入恶意SQL语句，绕过IP权限校验，进而获取数据库中的敏感信息（如管理员密码、用户个人信息），甚至可能通过高权限操作获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E5%9C%B0%E4%BA%A7ERP%E6%8E%A5%E5%8F%A3Service.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/o5p6q/article/details/153865479
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%98%8E%E6%BA%90ERP%E5%AD%98%E5%9C%A8SQL%E6%97%B6%E9%97%B4%E7%9B%B2%E6%B3%A8.md
- https://www.cnblogs.com/0day-li/p/19007085
- https://www.ddpoc.com/DVB-2023-5280.html
- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/stone/article/details/153804252
- https://avd.aliyun.com/detail?id=AVD-2025-2358
