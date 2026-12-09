---
title: XXL-JOB 任务调度中心 后台任意命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: xuxueli
product: XXL-JOB
published: '2025-07-21 15:32:17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AVe5Y-uheacCK9pjHXTbJMFwFvpbLeeLW53yKVyoHP7YUoKlSftMk5HOPplJ4fhNtwKBxVuUjUUQRYuZSAYEU0dUXKbyaoa_P0wcLi8l134tqgnK
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/63790.html
- https://blog.csdn.net/qq_36197704/article/details/115677154
- https://www.saury.net/2310.html
- https://www.cnblogs.com/LittleHann/p/17814440.html
- http://disk.scan.cm/zlsec/zlsec_info/document/wiki/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/XXL-JOB/XXL-JOB%20%E4%BB%BB%E5%8A%A1%E8%B0%83%E5%BA%A6%E4%B8%AD%E5%BF%83%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-27712
- https://r17a-17.github.io/2020/10/30/XXL-job%E4%BB%BB%E5%8A%A1%E8%B0%83%E5%BA%A6%E5%B9%B3%E5%8F%B0-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://github.com/xuxueli/xxl-job/issues/2979
- https://blog.csdn.net/weixin_39190897/article/details/135232151
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/XXL-JOB/XXL-JOB%20%E4%BB%BB%E5%8A%A1%E8%B0%83%E5%BA%A6%E4%B8%AD%E5%BF%83%20%E5%8F%8D%E5%BC%B9shell/
- https://cloud.tencent.com/developer/article/2436352
- https://www.ksyun.com/cms/notice/177.html
- https://www.cnblogs.com/vivovox/p/14310615.html
- https://cn-sec.com/archives/1587938.html
---

# XXL-JOB 任务调度中心 后台任意命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AVe5Y-uheacCK9pjHXTbJMFwFvpbLeeLW53yKVyoHP7YUoKlSftMk5HOPplJ4fhNtwKBxVuUjUUQRYuZSAYEU0dUXKbyaoa_P0wcLi8l134tqgnK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：XXL-JOB
- **收录日期**：2025-07-21 15:32:17
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/XXL-JOB-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/63790.html
- https://blog.csdn.net/qq_36197704/article/details/115677154
- https://www.saury.net/2310.html
- https://www.cnblogs.com/LittleHann/p/17814440.html
- http://disk.scan.cm/zlsec/zlsec_info/document/wiki/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/XXL-JOB/XXL-JOB%20%E4%BB%BB%E5%8A%A1%E8%B0%83%E5%BA%A6%E4%B8%AD%E5%BF%83%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-27712
- https://r17a-17.github.io/2020/10/30/XXL-job%E4%BB%BB%E5%8A%A1%E8%B0%83%E5%BA%A6%E5%B9%B3%E5%8F%B0-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://github.com/xuxueli/xxl-job/issues/2979
- https://blog.csdn.net/weixin_39190897/article/details/135232151
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/XXL-JOB/XXL-JOB%20%E4%BB%BB%E5%8A%A1%E8%B0%83%E5%BA%A6%E4%B8%AD%E5%BF%83%20%E5%8F%8D%E5%BC%B9shell/
- https://cloud.tencent.com/developer/article/2436352
- https://www.ksyun.com/cms/notice/177.html
- https://www.cnblogs.com/vivovox/p/14310615.html
- https://cn-sec.com/archives/1587938.html
