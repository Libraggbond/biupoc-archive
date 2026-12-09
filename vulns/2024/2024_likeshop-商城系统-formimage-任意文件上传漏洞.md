---
title: Likeshop 商城系统 formImage 任意文件上传漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: SHOP++
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OYGOa_82FcnFugQJ_T0DcU-uOY_l-R32LJXxh4YCNf6eSqLY5D05ak8hLAYOioY65SkgrkOwQwZjwGnf-j3usidfOJGjaAop-OTKNjC0cEpI9JVg
references:
- https://stack.chaitin.com/techblog/detail/278
- https://github.com/zan8in/wy876-POC/blob/main/Likeshop/Likeshop-formimage%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.lmboke.com/archives/likeshopren-yi-wen-jian-shang-chuan-lou-dong-cve-2024-0352
- https://blog.csdn.net/maxiluo/article/details/135865768
- https://cn-sec.com/archives/2399145.html
- https://zhuanlan.zhihu.com/p/598780174
- https://cn-sec.com/archives/2402015.html
- https://blog.csdn.net/shelter1234567/article/details/135918508
- https://www.sentinelone.com/vulnerability-database/cve-2024-0352/
- https://cn-sec.com/archives/2404317.html
- https://cn-sec.com/archives/2398446.html
- https://cn-sec.com/archives/2412513.html
---

# Likeshop 商城系统 formImage 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OYGOa_82FcnFugQJ_T0DcU-uOY_l-R32LJXxh4YCNf6eSqLY5D05ak8hLAYOioY65SkgrkOwQwZjwGnf-j3usidfOJGjaAop-OTKNjC0cEpI9JVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：SHOP++
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

Likeshop 商城系统存在任意文件上传漏洞，此漏洞是formImage对请求中的参数数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/techblog/detail/278
- https://github.com/zan8in/wy876-POC/blob/main/Likeshop/Likeshop-formimage%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.lmboke.com/archives/likeshopren-yi-wen-jian-shang-chuan-lou-dong-cve-2024-0352
- https://blog.csdn.net/maxiluo/article/details/135865768
- https://cn-sec.com/archives/2399145.html
- https://zhuanlan.zhihu.com/p/598780174
- https://cn-sec.com/archives/2402015.html
- https://blog.csdn.net/shelter1234567/article/details/135918508
- https://www.sentinelone.com/vulnerability-database/cve-2024-0352/
- https://cn-sec.com/archives/2404317.html
- https://cn-sec.com/archives/2398446.html
- https://cn-sec.com/archives/2412513.html
