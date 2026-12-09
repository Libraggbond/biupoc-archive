---
title: Smartbi setEngineAddress 权限绕过漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: smartbi
product: Smartbi
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nItp5-L3tqM_oDocnlQ7H_hMwx6oaGAq4Dy-neCFL84-Kv9bsRZ3IG5Itmm0KH_VQsJP6S7rCFSZVL5259P0OsbvoZg8gA
references:
- https://ho1l0w-by.github.io/2023/09/21/Smartbi%E7%B3%BB%E5%88%97%E6%BC%8F%E6%B4%9E%E8%AF%A6%E8%A7%A3%EF%BC%9A/
- https://www.rksec.cn/news_detail/144.html
- https://stack.chaitin.com/vuldb/detail/a610bea1-cde7-4c5a-97e7-cf885280458f
- https://qkl.seebug.org/vuldb/ssvid-99716
- https://zhuanlan.zhihu.com/p/651907254
- https://www.secrss.com/articles/58121?app=1
- https://x.threatbook.com/v5/article?threatInfoID=52904
- https://www.snakin.top/posts/smartbi%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9Ev11/
- https://blog.csdn.net/qq_53003652/article/details/135069768
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-20219
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-8-3-%E3%80%90%E5%A4%8D%E7%8E%B0%E3%80%91Smartbi%20%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E8%AF%A6%E7%BB%86%E5%88%86%E6%9E%90.md
- http://www.sxxdckj.com/cms/a/Smartbi-setEngineAddress-quan-xian-rao-guo-lou-dong.html
---

# Smartbi setEngineAddress 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nItp5-L3tqM_oDocnlQ7H_hMwx6oaGAq4Dy-neCFL84-Kv9bsRZ3IG5Itmm0KH_VQsJP6S7rCFSZVL5259P0OsbvoZg8gA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Smartbi
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

Smartbi存在权限绕过漏洞，该漏洞是由于setEngineAddress接口对用户的权限校验不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ho1l0w-by.github.io/2023/09/21/Smartbi%E7%B3%BB%E5%88%97%E6%BC%8F%E6%B4%9E%E8%AF%A6%E8%A7%A3%EF%BC%9A/
- https://www.rksec.cn/news_detail/144.html
- https://stack.chaitin.com/vuldb/detail/a610bea1-cde7-4c5a-97e7-cf885280458f
- https://qkl.seebug.org/vuldb/ssvid-99716
- https://zhuanlan.zhihu.com/p/651907254
- https://www.secrss.com/articles/58121?app=1
- https://x.threatbook.com/v5/article?threatInfoID=52904
- https://www.snakin.top/posts/smartbi%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9Ev11/
- https://blog.csdn.net/qq_53003652/article/details/135069768
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-20219
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-8-3-%E3%80%90%E5%A4%8D%E7%8E%B0%E3%80%91Smartbi%20%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E8%AF%A6%E7%BB%86%E5%88%86%E6%9E%90.md
- http://www.sxxdckj.com/cms/a/Smartbi-setEngineAddress-quan-xian-rao-guo-lou-dong.html
