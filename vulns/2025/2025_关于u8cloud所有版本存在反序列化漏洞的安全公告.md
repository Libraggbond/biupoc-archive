---
title: 关于U8cloud所有版本存在反序列化漏洞的安全公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: U8cloud
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IDRGaPwQk4JDBDnTQns_GLweT3IrWOmSI3fPbtZ7siaJCt7bK9As1Rqi_GUs_XRsH6gXnw7Ubqo40SoAdLQtNeglqMSHWaX7CQA9rZFT0_GnbMCzYz5M1K6KRQ
references:
- https://www.h3c.com/cn/d_202310/1949410_30003_0.htm
- https://www.secrss.com/articles/59025
- https://blog.nsfocus.net/u8cloud-servicedispatcher/
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdp8g
- https://security.yonyou.com/#/patchInfo?foreignKey=7bd5b43e2c984a618b2b1d3f288110ae
- https://stack.chaitin.com/techblog/detail/155
- https://zhuanlan.zhihu.com/p/657551322
- https://avd.aliyun.com/detail?id=AVD-2023-1686894
---

# 关于U8cloud所有版本存在反序列化漏洞的安全公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IDRGaPwQk4JDBDnTQns_GLweT3IrWOmSI3fPbtZ7siaJCt7bK9As1Rqi_GUs_XRsH6gXnw7Ubqo40SoAdLQtNeglqMSHWaX7CQA9rZFT0_GnbMCzYz5M1K6KRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：U8cloud
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

攻击者通过发送恶意数据包，利用反序列化数据包，达到命令执行的效果，导致系统被攻击与控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_202310/1949410_30003_0.htm
- https://www.secrss.com/articles/59025
- https://blog.nsfocus.net/u8cloud-servicedispatcher/
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdp8g
- https://security.yonyou.com/#/patchInfo?foreignKey=7bd5b43e2c984a618b2b1d3f288110ae
- https://stack.chaitin.com/techblog/detail/155
- https://zhuanlan.zhihu.com/p/657551322
- https://avd.aliyun.com/detail?id=AVD-2023-1686894
