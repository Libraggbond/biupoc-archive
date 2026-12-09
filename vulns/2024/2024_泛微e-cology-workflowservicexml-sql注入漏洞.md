---
title: 泛微e-cology WorkflowServiceXml SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 泛微
product: 泛微e-cology
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0DRtNQWUZe1uC-zjpxbQxbSvMSBB0E-N6LRcrNTdH7hrdAvzoEyqFnPDdSo2Yu6iq3qRvtl0VQMNNuFPEHFrAfRx9ki1AFMTAkucLw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology%E6%8E%A5%E5%8F%A3WorkflowServiceXml%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2437209
- https://www.secrss.com/articles/68103?app=1
- https://rivers.chaitin.cn/blog/cq940v90lnechd242lh0
- https://zhuanlan.zhihu.com/p/653810927
- https://wlaq.njupt.edu.cn/2024/0718/c14800a267874/page.htm
- https://blog.csdn.net/wuwenshequ/article/details/142184860
- https://stack.chaitin.com/vuldb/detail/ee958c22-c331-443e-bcda-3759dc369f8b
- https://www.ddpoc.com/DVB-2023-4189.html
- https://wx.zsxq.com/group/555848225184/topic/4844144882251418
---

# 泛微e-cology WorkflowServiceXml SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0DRtNQWUZe1uC-zjpxbQxbSvMSBB0E-N6LRcrNTdH7hrdAvzoEyqFnPDdSo2Yu6iq3qRvtl0VQMNNuFPEHFrAfRx9ki1AFMTAkucLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：泛微e-cology
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

泛微e-cology中存在SQL注入漏洞，此漏洞是由于WorkflowServiceXml未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology%E6%8E%A5%E5%8F%A3WorkflowServiceXml%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2437209
- https://www.secrss.com/articles/68103?app=1
- https://rivers.chaitin.cn/blog/cq940v90lnechd242lh0
- https://zhuanlan.zhihu.com/p/653810927
- https://wlaq.njupt.edu.cn/2024/0718/c14800a267874/page.htm
- https://blog.csdn.net/wuwenshequ/article/details/142184860
- https://stack.chaitin.com/vuldb/detail/ee958c22-c331-443e-bcda-3759dc369f8b
- https://www.ddpoc.com/DVB-2023-4189.html
- https://wx.zsxq.com/group/555848225184/topic/4844144882251418
