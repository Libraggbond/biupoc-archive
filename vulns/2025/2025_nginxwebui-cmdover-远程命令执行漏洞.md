---
title: nginxWebUI cmdOver 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: nginx
product: nginx WebUI
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XYCZ4lezOpI1wivPVYXfmN3kEWYK_85f6Jc4nTGnCLcNEhVsu9yHhIqqwSWbjKpDLRnnj_cm1Tws-99F62LzipnWcQpGDQ
references:
- https://www.saury.net/2475.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/nginxWebUI-cmdOver-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/640514269
- https://cloud.tencent.com/developer/article/2313332
- https://stack.chaitin.com/techblog/detail/118
- https://developer.aliyun.com/article/1338560
- https://cn-sec.com/archives/1859612.html
- https://www.h3c.com/cn/d_202309/1930895_30003_0.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-20271
- https://www.ddpoc.com/DVB-2024-6875.html
---

# nginxWebUI cmdOver 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XYCZ4lezOpI1wivPVYXfmN3kEWYK_85f6Jc4nTGnCLcNEhVsu9yHhIqqwSWbjKpDLRnnj_cm1Tws-99F62LzipnWcQpGDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：nginx WebUI
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

nginxWebUI cmdOver 接口存在远程命令执行漏洞，攻击者通过漏洞可以获取到服务器权限，执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.saury.net/2475.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/nginxWebUI-cmdOver-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/640514269
- https://cloud.tencent.com/developer/article/2313332
- https://stack.chaitin.com/techblog/detail/118
- https://developer.aliyun.com/article/1338560
- https://cn-sec.com/archives/1859612.html
- https://www.h3c.com/cn/d_202309/1930895_30003_0.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-20271
- https://www.ddpoc.com/DVB-2024-6875.html
