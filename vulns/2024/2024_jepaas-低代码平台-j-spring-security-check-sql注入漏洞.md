---
title: JEPaaS 低代码平台 j_spring_security_check SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: spring
product: JEPaaS
published: '2024-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bymQp8ssHzYRs4ZN7zHMl2ccI3lodJ7PvUZLKgRtZ3M4PmtBYgkw3ClWDDymvnCtfldAXUGeMjZgUP59SB9yziv8p5dJxECeXokoEcEufEM0BoLk3_TuiGg
references:
- https://github.com/Sec-Fork/POC-20240918/blob/main/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0j_spring_security_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2024-46535
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0j_spring_security_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.sxxdckj.com/cms/a/JEPaaS-SQL-zhu-ru-lou-dong.html
- https://wiki.shikangsi.com/profile/2/?page=20
- https://www.ddpoc.com/DVB-2024-7181.html
- https://cn-sec.com/archives/2805382.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/2401_84969310/article/details/138777769
- https://www.6cloudtech.com/portal/article/index/id/1371.html
---

# JEPaaS 低代码平台 j_spring_security_check SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bymQp8ssHzYRs4ZN7zHMl2ccI3lodJ7PvUZLKgRtZ3M4PmtBYgkw3ClWDDymvnCtfldAXUGeMjZgUP59SB9yziv8p5dJxECeXokoEcEufEM0BoLk3_TuiGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JEPaaS
- **收录日期**：2024-06-13
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20240918/blob/main/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0j_spring_security_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2024-46535
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0/JEPaaS%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0j_spring_security_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.sxxdckj.com/cms/a/JEPaaS-SQL-zhu-ru-lou-dong.html
- https://wiki.shikangsi.com/profile/2/?page=20
- https://www.ddpoc.com/DVB-2024-7181.html
- https://cn-sec.com/archives/2805382.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/2401_84969310/article/details/138777769
- https://www.6cloudtech.com/portal/article/index/id/1371.html
