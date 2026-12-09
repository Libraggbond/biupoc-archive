---
title: XXL-JOB 调度中心默认 accessToken 存在鉴权绕过
cve: ''
severity: 中危
type: 不安全的配置
vendor: xuxueli
product: XXL-JOB
published: '2023-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o9TyKBsdKCL5f_cVnsGMQ2jYH5yMAUprniZbDJetGet9mt_x45n_hfSvH8iUcYEBz3zVk9qiYaDg-1TkxFciEOA7aiJC3XNKj1tm5FHAZdgWJFa3
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-%E9%BB%98%E8%AE%A4-accessToken-%E8%BA%AB%E4%BB%BD%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_59405467/article/details/134406720
- https://cloud.tencent.com/developer/article/2436352
- https://www.cnblogs.com/chm0d/p/17805168.html
- https://bbs.chaitin.cn/topic/5034
- https://comate.baidu.com/zh/page/8kwbt692bec
- https://github.com/projectdiscovery/nuclei-templates/issues/8523
- https://cloud.tencent.com/developer/article/2470145
- https://x.threatbook.com/v5/article?threatInfoID=96052
- https://www.cnblogs.com/LittleHann/p/17814440.html
---

# XXL-JOB 调度中心默认 accessToken 存在鉴权绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o9TyKBsdKCL5f_cVnsGMQ2jYH5yMAUprniZbDJetGet9mt_x45n_hfSvH8iUcYEBz3zVk9qiYaDg-1TkxFciEOA7aiJC3XNKj1tm5FHAZdgWJFa3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：不安全的配置
- **影响产品**：XXL-JOB
- **收录日期**：2023-11-01
- **PoC 状态**：Not yet public

## 描述

XXL-JOB 是一个分布式任务调度平台，用于定时执行和管理任务。在 XXL-JOB 中，该框架用于调度通讯的 accessToken 并不是随机生成，并且其默认值是存储在 application.properties 配置文件中，导致攻击者可以利用默认的 accessToken 访问调度中心。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-%E9%BB%98%E8%AE%A4-accessToken-%E8%BA%AB%E4%BB%BD%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_59405467/article/details/134406720
- https://cloud.tencent.com/developer/article/2436352
- https://www.cnblogs.com/chm0d/p/17805168.html
- https://bbs.chaitin.cn/topic/5034
- https://comate.baidu.com/zh/page/8kwbt692bec
- https://github.com/projectdiscovery/nuclei-templates/issues/8523
- https://cloud.tencent.com/developer/article/2470145
- https://x.threatbook.com/v5/article?threatInfoID=96052
- https://www.cnblogs.com/LittleHann/p/17814440.html
