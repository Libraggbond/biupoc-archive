---
title: 铭飞-MCMS list.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: mingsoft
product: MCMS
published: '2025-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LrbBF_KEPCLGVczmn_8VBBT_SF_i7fUuL3RKwVm3D8P5xP7ZTsiFZiEmhsxQEd83beRo-ZipA9_Ry0tjB2A
references:
- https://www.secevery.com/toBugInfo?id=1902263861916778497
- https://www.ddpoc.com/DVB-2024-6990.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS%20list%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://gitee.com/mingSoft/MCMS/issues/I8MAJK
- https://avd.aliyun.com/detail?id=AVD-2022-4375
- https://blog.csdn.net/2401_84247726/article/details/137662422
- https://cn-sec.com/archives/2366899.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS-search%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214033
- https://cn-sec.com/archives/2701439.html
---

# 铭飞-MCMS list.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LrbBF_KEPCLGVczmn_8VBBT_SF_i7fUuL3RKwVm3D8P5xP7ZTsiFZiEmhsxQEd83beRo-ZipA9_Ry0tjB2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：MCMS
- **收录日期**：2025-02-10
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1902263861916778497
- https://www.ddpoc.com/DVB-2024-6990.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS%20list%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://gitee.com/mingSoft/MCMS/issues/I8MAJK
- https://avd.aliyun.com/detail?id=AVD-2022-4375
- https://blog.csdn.net/2401_84247726/article/details/137662422
- https://cn-sec.com/archives/2366899.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS-search%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214033
- https://cn-sec.com/archives/2701439.html
