---
title: 用友 GRP-U8 fastjson 反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 用友
product: 用友GRP-U8
published: '2024-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/spYfvO2q_x00Choi99dKsLAUdl2JI75NdZ4jMGPuPPHEalHureZ4SQ9boqwmv1lCNQ8sxgaZ9979wvAiPki7S4P-1xk
references:
- https://github.com/novysodope/fupo_for_yonyou
- https://gitee.com/hxyue/POC1
- https://juejin.cn/post/6976258038265020447
- https://github.com/Nriver/wy876-POC
- https://wx.zsxq.com/group/15288818145542/topic/4844284155824858
- https://zhuanlan.zhihu.com/p/4249525215
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://www.venustech.com.cn/new_type/mzsjgg/20230328/25374.html
- https://www.aqtd.com/nd.jsp?id=5288
---

# 用友 GRP-U8 fastjson 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/spYfvO2q_x00Choi99dKsLAUdl2JI75NdZ4jMGPuPPHEalHureZ4SQ9boqwmv1lCNQ8sxgaZ9979wvAiPki7S4P-1xk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友GRP-U8
- **收录日期**：2024-07-04
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/novysodope/fupo_for_yonyou
- https://gitee.com/hxyue/POC1
- https://juejin.cn/post/6976258038265020447
- https://github.com/Nriver/wy876-POC
- https://wx.zsxq.com/group/15288818145542/topic/4844284155824858
- https://zhuanlan.zhihu.com/p/4249525215
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://www.venustech.com.cn/new_type/mzsjgg/20230328/25374.html
- https://www.aqtd.com/nd.jsp?id=5288
