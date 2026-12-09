---
title: 用友-U8-Cloud esnserver 接口存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友U8 Cloud
published: '2024-10-15 14:24:17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PECUC-mFcZROFDrhlX-qReh_TA6ZZyGu_-ies8JTqZmPUbY6llDXMpqt0LQ7b-iNWfov8vuQf4bh33CRsvZwVL73RCAIdkBQvPYeiuN8a-6DCchL9ondhXI
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3esnserver%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3274241.html
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://www.ufida168.com/support_detail/1697.html
- https://www.cnblogs.com/cwkiller/p/19030876
- https://ddpoc.com/DVB-2024-8327.html
- https://cn-sec.com/archives/3361384.html
- https://www.secevery.com/toBugInfo?id=1866783711184076802
---

# 用友-U8-Cloud esnserver 接口存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PECUC-mFcZROFDrhlX-qReh_TA6ZZyGu_-ies8JTqZmPUbY6llDXMpqt0LQ7b-iNWfov8vuQf4bh33CRsvZwVL73RCAIdkBQvPYeiuN8a-6DCchL9ondhXI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-10-15 14:24:17
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3esnserver%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3274241.html
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://www.ufida168.com/support_detail/1697.html
- https://www.cnblogs.com/cwkiller/p/19030876
- https://ddpoc.com/DVB-2024-8327.html
- https://cn-sec.com/archives/3361384.html
- https://www.secevery.com/toBugInfo?id=1866783711184076802
