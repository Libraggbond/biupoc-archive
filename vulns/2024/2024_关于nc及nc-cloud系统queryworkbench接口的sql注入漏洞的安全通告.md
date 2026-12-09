---
title: 关于NC及NC Cloud系统queryworkbench接口的SQL注入漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC NC Cloud
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RYDbFB4g5_bH7CPWosKo3_HKMrpPjqAOp0lxW-KvWXRCnvAdKwjH-5qDWdMvAMmjmqwtixZC8yoYIRS6dmEDyiWZNkAMs0T5Ts3WSLyvfcMIqsXo2pIPiTk7yVJviJVJuPtXAj_q4R25
references:
- https://www.ufida168.com/case_detail/2983.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryPsnInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
- https://www.cnblogs.com/0day-li/p/19007070
---

# 关于NC及NC Cloud系统queryworkbench接口的SQL注入漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RYDbFB4g5_bH7CPWosKo3_HKMrpPjqAOp0lxW-KvWXRCnvAdKwjH-5qDWdMvAMmjmqwtixZC8yoYIRS6dmEDyiWZNkAMs0T5Ts3WSLyvfcMIqsXo2pIPiTk7yVJviJVJuPtXAj_q4R25) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC NC Cloud
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

NC及NC CLOUD系统可利用queryworkbench接口的SQL注入漏洞，实现获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/2983.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryPsnInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
- https://www.cnblogs.com/0day-li/p/19007070
