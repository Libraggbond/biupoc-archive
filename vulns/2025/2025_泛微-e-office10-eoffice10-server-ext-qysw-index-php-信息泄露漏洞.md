---
title: 泛微 E-Office10 /eoffice10/server/ext/qysw/index.php 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露,两高一弱
vendor: 泛微
product: 泛微E Office10
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YtD1sag_RyOiYLuW5WvBnBayAE781ONke_fojx5H8kRfRPqfyTAeg11tJKFuJqpHMBsfVGNB9HJq5LQYozhVvzEWoh5HEZqGv5VnJnq9kDBGKVMqMgHa1D-k_LGRqQ
references:
- https://stack.chaitin.com/techblog/detail/180
- https://download.xray.cool/vul/453vul.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://cn-sec.com/archives/3078959.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office10%E7%B3%BB%E7%BB%9Fschema_mysql.sql%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
---

# 泛微 E-Office10 /eoffice10/server/ext/qysw/index.php 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YtD1sag_RyOiYLuW5WvBnBayAE781ONke_fojx5H8kRfRPqfyTAeg11tJKFuJqpHMBsfVGNB9HJq5LQYozhVvzEWoh5HEZqGv5VnJnq9kDBGKVMqMgHa1D-k_LGRqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露,两高一弱
- **影响产品**：泛微E Office10
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

泛微E-Office10是一款企业级办公自动化系统，主要用于优化和管理企业的文档、信息流转、协作与沟通工作流程。系统的 /eoffice10/server/ext/qysw/index.php 接口存在信息泄露漏洞，攻击者可以利用该漏洞获取敏感信息，如用户列表，可能导致进一步的攻击，如身份冒充和社会工程攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/techblog/detail/180
- https://download.xray.cool/vul/453vul.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://cn-sec.com/archives/3078959.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office10%E7%B3%BB%E7%BB%9Fschema_mysql.sql%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
