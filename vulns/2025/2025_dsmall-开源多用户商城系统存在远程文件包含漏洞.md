---
title: DSMall 开源多用户商城系统存在远程文件包含漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: DSMall
published: '2025-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wfDABDFUVWvphUQ8x3MwAFcs81r5uK1QU3H2r9L00fgA0H2Kqfrffosl4uVAypolkkEV5amUQp1scnGTCxkQiKdv1OVeNCtQkQvuPca-5pdJMIYd6NrgwvbXuw
references:
- https://ddpoc.com/DVB-2025-8729.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://stack.chaitin.com/poc/detail/5032
- https://www.gm7.org/archives/32778
- https://x1lys.github.io/page/5/index.html
- https://bdziyi.com/tag/%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB/
---

# DSMall 开源多用户商城系统存在远程文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wfDABDFUVWvphUQ8x3MwAFcs81r5uK1QU3H2r9L00fgA0H2Kqfrffosl4uVAypolkkEV5amUQp1scnGTCxkQiKdv1OVeNCtQkQvuPca-5pdJMIYd6NrgwvbXuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：DSMall
- **收录日期**：2025-01-23
- **PoC 状态**：Not yet public

## 描述

DSMall是长沙德尚网络科技有限公司开发的多用户商城系统，基于thinkphp框架开发，其中5.x版本存在远程文件包含漏洞，攻击者利用漏洞可获取服务器权限信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-8729.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://stack.chaitin.com/poc/detail/5032
- https://www.gm7.org/archives/32778
- https://x1lys.github.io/page/5/index.html
- https://bdziyi.com/tag/%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB/
