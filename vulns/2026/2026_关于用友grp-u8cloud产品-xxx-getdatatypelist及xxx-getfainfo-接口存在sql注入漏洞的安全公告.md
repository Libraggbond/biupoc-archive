---
title: 关于用友GRP-U8Cloud产品(XXX/getDataTypeList及XXX/getFAInfo)接口存在SQL注入漏洞的安全公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pY-5vWKg-fQHNjvPuiXGmTRyjlT8sC5OhglAYOAnPuD4j3Nriu0do0aFzPYMA9mRdAH-z729gKhXfh-a-j4WAEWzMWnuRvrYDiBb7Hklx0xpe2dbLa-ZxNCgTnO3dB4JVHK_gRdwYkgcIfYzKHjkeppEfuzJ_SASF_TPZd50mD-DcFw
references:
- https://www.ihonker.com/thread-32826-1-1.html
- https://security.yonyou.com/#/patchInfo?identifier=1570e29028a24472a18ee5b29436276f
- https://www.secrss.com/articles/59147
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
---

# 关于用友GRP-U8Cloud产品(XXX/getDataTypeList及XXX/getFAInfo)接口存在SQL注入漏洞的安全公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pY-5vWKg-fQHNjvPuiXGmTRyjlT8sC5OhglAYOAnPuD4j3Nriu0do0aFzPYMA9mRdAH-z729gKhXfh-a-j4WAEWzMWnuRvrYDiBb7Hklx0xpe2dbLa-ZxNCgTnO3dB4JVHK_gRdwYkgcIfYzKHjkeppEfuzJ_SASF_TPZd50mD-DcFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-03-02
- **PoC 状态**：Not yet public

## 描述

通过对接口入参进行SQL语法拼接，数据库执行了特性语法并返回了预期内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ihonker.com/thread-32826-1-1.html
- https://security.yonyou.com/#/patchInfo?identifier=1570e29028a24472a18ee5b29436276f
- https://www.secrss.com/articles/59147
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
