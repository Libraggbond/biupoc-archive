---
title: XXL-JOB Executor /run 代码执行漏洞
cve: ''
severity: 高危
type: 代码执行,两高一弱2025
vendor: xuxueli
product: XXL-JOB
published: '2025-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/chOdJhkQp8xZd9nu2Ooe3ee5bl7K91DeYYgpmJob19MdT14ILQ0SygD54NC0Fqa4b-a6JCHDVXiIIErPJ61qHkI
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-executor-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://szczecin.github.io/2023/09/03/XXL-JOB-Executor/
- https://cloud.tencent.com/developer/article/2520122
- https://www.cnblogs.com/LittleHann/p/17814440.html
- https://github.com/mrknow001/xxl-job-rce
- https://blog.csdn.net/qq_59201520/article/details/129816447
- https://zgao.top/xxl-job-api%E6%8E%A5%E5%8F%A3%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://rivers.chaitin.cn/blog/cq950j90lnechd244frg
- https://www.cnblogs.com/wavewindsor/p/17875044.html
- https://www.ksyun.com/cms/notice/177.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-%E9%BB%98%E8%AE%A4-accessToken-%E8%BA%AB%E4%BB%BD%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
---

# XXL-JOB Executor /run 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/chOdJhkQp8xZd9nu2Ooe3ee5bl7K91DeYYgpmJob19MdT14ILQ0SygD54NC0Fqa4b-a6JCHDVXiIIErPJ61qHkI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行,两高一弱2025
- **影响产品**：XXL-JOB
- **收录日期**：2025-07-23
- **PoC 状态**：Not yet public

## 描述

XXL-JOB是一款分布式任务调度平台，其核心设计目标是快速开发、简单学习、轻量级和易扩展。XXL-JOB executor的/run接口存在未授权访问漏洞，攻击者无需身份验证即可通过该接口发送恶意请求，可能导致远程命令执行或直接控制服务器，实际风险极高。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-executor-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://szczecin.github.io/2023/09/03/XXL-JOB-Executor/
- https://cloud.tencent.com/developer/article/2520122
- https://www.cnblogs.com/LittleHann/p/17814440.html
- https://github.com/mrknow001/xxl-job-rce
- https://blog.csdn.net/qq_59201520/article/details/129816447
- https://zgao.top/xxl-job-api%E6%8E%A5%E5%8F%A3%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://rivers.chaitin.cn/blog/cq950j90lnechd244frg
- https://www.cnblogs.com/wavewindsor/p/17875044.html
- https://www.ksyun.com/cms/notice/177.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-%E9%BB%98%E8%AE%A4-accessToken-%E8%BA%AB%E4%BB%BD%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
