---
title: SpringBlade SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: spring
product: SpringBlade
published: '2023-08-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9c-XczmX6GZcdO27u8kntG5VOb1TK_qw360NIOPHFltY0yA3nzHOC6UndM8juC5Pt-Rx4A
references:
- https://avd.aliyun.com/detail?id=AVD-2022-27360
- https://sns.bladex.cn/q-7630.html
- https://s31k31.github.io/2020/08/01/SpringBlade_SQLi/
- https://qkl.seebug.org/vuldb/ssvid-99730
- https://blog.csdn.net/weixin_44337800/article/details/141229531
- https://github.com/chillzhuang/SpringBlade/issues/9
- https://github.com/chillzhuang/SpringBlade/issues/32
- https://sns.bladex.cn/q-12150.html
- https://www.lmboke.com/archives/springblade-export-user-sql-zhu-ru-lou-dong
- https://www.ddpoc.com/DVB-2024-6364.html
---

# SpringBlade SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9c-XczmX6GZcdO27u8kntG5VOb1TK_qw360NIOPHFltY0yA3nzHOC6UndM8juC5Pt-Rx4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：SpringBlade
- **收录日期**：2023-08-30
- **PoC 状态**：Not yet public

## 描述

布雷德网络科技 SpringBlade是中国布雷德网络科技公司的一套微服务开发平台。 SpringBlade V3.6.0版本存在安全漏洞，该漏洞源于在执行SQL查询时，用户提交的参数没有用引号括起来，从而导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-27360
- https://sns.bladex.cn/q-7630.html
- https://s31k31.github.io/2020/08/01/SpringBlade_SQLi/
- https://qkl.seebug.org/vuldb/ssvid-99730
- https://blog.csdn.net/weixin_44337800/article/details/141229531
- https://github.com/chillzhuang/SpringBlade/issues/9
- https://github.com/chillzhuang/SpringBlade/issues/32
- https://sns.bladex.cn/q-12150.html
- https://www.lmboke.com/archives/springblade-export-user-sql-zhu-ru-lou-dong
- https://www.ddpoc.com/DVB-2024-6364.html
