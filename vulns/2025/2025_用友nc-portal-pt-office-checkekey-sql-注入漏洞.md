---
title: 用友NC /portal/pt/office/checkekey SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: microsoft
product: 用友
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B6-hqpPqDkMtDDAU4Q8D-MJIcB1T4Unc0QD8CnLfCSPNdFxE3C51uG4RObyCn1Y4HLNEg1iZNK9gkj5NDh2kvLBXKnpTi3Rmx-2D1Uxq
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3checkekey%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-37013).md
- https://ddpoc.com/DVB-2025-8700.html
- https://cn-sec.com/archives/3616878.html
- https://cn-sec.com/archives/3758475.html
- https://nic.oit.edu.cn/info/1038/3771.htm
- https://github.com/chainreactors/picker/issues/805
- https://cn-sec.com/archives/tag/checkekey
---

# 用友NC /portal/pt/office/checkekey SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B6-hqpPqDkMtDDAU4Q8D-MJIcB1T4Unc0QD8CnLfCSPNdFxE3C51uG4RObyCn1Y4HLNEg1iZNK9gkj5NDh2kvLBXKnpTi3Rmx-2D1Uxq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

用友NC是一套企业资源规划（ERP）系统，旨在帮助企业提高运营效率、优化资源利用和提升管理水平。该漏洞存在于用友NC系统的 /portal/pt/office/checkekey 接口中，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息（如管理员密码、用户个人信息），甚至在高权限情况下向服务器写入恶意代码，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3checkekey%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-37013).md
- https://ddpoc.com/DVB-2025-8700.html
- https://cn-sec.com/archives/3616878.html
- https://cn-sec.com/archives/3758475.html
- https://nic.oit.edu.cn/info/1038/3771.htm
- https://github.com/chainreactors/picker/issues/805
- https://cn-sec.com/archives/tag/checkekey
