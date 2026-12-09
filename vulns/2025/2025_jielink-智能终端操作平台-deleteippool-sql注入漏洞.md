---
title: JieLink+智能终端操作平台 DeleteIpPool SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: JieLink+智能终端操作平台
published: '2025-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9mtmY22cggUX2uuMo9yhpkl07FiNs34Rh7BLehYvtkPGDi3yMpPrB1CHwtrtdAwb4LjIvdsonk0qrAWw-v8XrFxCtq1lOwaGhDdke3sIGMMN7ryUfaLFzQ
references:
- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4223838.html
- https://www.ddpoc.com/DVB-2022-3571.html
- https://starmap.dbappsecurity.com.cn/info/6410
- https://avd.aliyun.com/detail?id=AVD-2021-895916
- https://nosec.org/m/share/5899.html
- https://wiki.tntsec.com/docs/bug/webapp/JieLink/JieLink_%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0GetVoucherDelaySummary%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
---

# JieLink+智能终端操作平台 DeleteIpPool SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9mtmY22cggUX2uuMo9yhpkl07FiNs34Rh7BLehYvtkPGDi3yMpPrB1CHwtrtdAwb4LjIvdsonk0qrAWw-v8XrFxCtq1lOwaGhDdke3sIGMMN7ryUfaLFzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JieLink+智能终端操作平台
- **收录日期**：2025-04-18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4223838.html
- https://www.ddpoc.com/DVB-2022-3571.html
- https://starmap.dbappsecurity.com.cn/info/6410
- https://avd.aliyun.com/detail?id=AVD-2021-895916
- https://nosec.org/m/share/5899.html
- https://wiki.tntsec.com/docs/bug/webapp/JieLink/JieLink_%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0GetVoucherDelaySummary%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
