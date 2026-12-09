---
title: 用友U8 MonitorServleth 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: 用友
product: 用友U8+
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rNA-ZQQ_gqeCfT-VRfm5vS-ARVR9cLeBhKU6-0mFaW6b6h1LxG4Eg-qTZw7FvrmUqaiyL-uJ108b2Jp6amYQPgcmtddRbbfD64cYww
references:
- https://github.com/novysodope/fupo_for_yonyou
- https://comate.baidu.com/zh/page/s0y5eivjdua
- https://stack.chaitin.com/vuldb/detail/8f2ce9a8-99bf-470f-aba1-d39f2cf6ac4f
- https://x.threatbook.com/v5/article?threatInfoID=95159
- https://blog.csdn.net/qq_39573664/article/details/135216549
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%20U8%20cloud%20MonitorServlet%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1878574.html
---

# 用友U8 MonitorServleth 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rNA-ZQQ_gqeCfT-VRfm5vS-ARVR9cLeBhKU6-0mFaW6b6h1LxG4Eg-qTZw7FvrmUqaiyL-uJ108b2Jp6amYQPgcmtddRbbfD64cYww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：用友U8+
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

Yonyou U8存在远程代码执行漏洞，此漏洞是对用户上传至 MonitorServleth 数据的验证不充分所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/novysodope/fupo_for_yonyou
- https://comate.baidu.com/zh/page/s0y5eivjdua
- https://stack.chaitin.com/vuldb/detail/8f2ce9a8-99bf-470f-aba1-d39f2cf6ac4f
- https://x.threatbook.com/v5/article?threatInfoID=95159
- https://blog.csdn.net/qq_39573664/article/details/135216549
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%20U8%20cloud%20MonitorServlet%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1878574.html
