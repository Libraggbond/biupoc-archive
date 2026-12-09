---
title: 亿赛通电子文档安全管理系统 /CDGServer3/druid/submitLogin 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: apache
product: 亿赛通电子文档安全管理系统
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jNV7yasS38WyriIQPkm_eLuzM--YKto456lkvL1Tw7hvf4lox3nFs-1wth9I44UOaYH7T6mqnpiiuNDJTjBM1m2ZHSUEcwOVYep8shu_RSetwsndLsYMgcVxETyfdKVgHl1dAk3vycKDWHNlsZv0luTQ7A
references:
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A83%E5%A4%84%E5%BC%B1%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3351967.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/src/commit/e72a99b3c7359ee557b29ad2b628ec1233f64d9d/poc/SE-Poc/Esafennet-druid-WeakPass.yaml
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/branch/main/poc/SE-Poc/Esafennet-druid-WeakPass.yaml
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 亿赛通电子文档安全管理系统 /CDGServer3/druid/submitLogin 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jNV7yasS38WyriIQPkm_eLuzM--YKto456lkvL1Tw7hvf4lox3nFs-1wth9I44UOaYH7T6mqnpiiuNDJTjBM1m2ZHSUEcwOVYep8shu_RSetwsndLsYMgcVxETyfdKVgHl1dAk3vycKDWHNlsZv0luTQ7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统是一款专为机关、金融及企事业单位设计的电子文档安全管理软件，提供全生命周期的数据保护。系统的 /CDGServer3/druid/submitLogin 接口存在默认口令漏洞，攻击者可利用默认凭据登录管理后台，进而获取系统敏感信息或进行进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A83%E5%A4%84%E5%BC%B1%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3351967.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/src/commit/e72a99b3c7359ee557b29ad2b628ec1233f64d9d/poc/SE-Poc/Esafennet-druid-WeakPass.yaml
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/branch/main/poc/SE-Poc/Esafennet-druid-WeakPass.yaml
- https://zhuanlan.zhihu.com/p/1932214870562047555
