---
title: 用友-移动系统管理平台 init 接口SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友-移动系统管理平台
published: '2023-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3reRsuSZRtWrlioRix6apAyLGbmd6T29m9TSVENOL5QUh9iUMMsHB5E9uZyg1HPZvEeM8sf6iNaCXwXelUrfe9odFvx8D4aurAOFPtzKrjr5mXmc9A
references:
- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8B%E7%A7%BB%E5%8A%A8%E7%B3%BB%E7%BB%9F%E7%AE%A1%E7%90%86_maportal_appmanager_init_appname_sql%E6%B3%A8%E5%85%A5.py
- https://cn-sec.com/archives/2087949.html
- https://github.com/luck-ying/Library-POC
- https://blog.csdn.net/weixin_58134620/article/details/137688011
---

# 用友-移动系统管理平台 init 接口SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3reRsuSZRtWrlioRix6apAyLGbmd6T29m9TSVENOL5QUh9iUMMsHB5E9uZyg1HPZvEeM8sf6iNaCXwXelUrfe9odFvx8D4aurAOFPtzKrjr5mXmc9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友-移动系统管理平台
- **收录日期**：2023-10-07
- **PoC 状态**：Not yet public

## 描述

用友-移动系统管理 /maportal/appmanager/init 接口存在sql注入漏洞，可导致系统敏感信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8B%E7%A7%BB%E5%8A%A8%E7%B3%BB%E7%BB%9F%E7%AE%A1%E7%90%86_maportal_appmanager_init_appname_sql%E6%B3%A8%E5%85%A5.py
- https://cn-sec.com/archives/2087949.html
- https://github.com/luck-ying/Library-POC
- https://blog.csdn.net/weixin_58134620/article/details/137688011
