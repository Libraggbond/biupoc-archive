---
title: 用友NC JiuQiClientReqDispatch 远程代码执行漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 用友
product: 用友NC
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NweHi2G4oX9YESz3EPJ5hNO3cEu4BeXxmD2Nplk30osCnoXmJhekDtnnWK8Ull8sKWRvfMv9eF546uGaci-YaMsWCAL_trOmFsFJdW6h_En3e3Q
references:
- https://cn-sec.com/archives/2930054.html
- https://blog.csdn.net/m0_46699477/article/details/129997910
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://stack.chaitin.com/poc/detail/4161
- https://www.zhujib.com/bai-du-yun-fang-hu-4-yue-gui-ze-ku-zai-sheng-ji-xin-zeng-40-tiao-gui-ze-jing-zhun.html
---

# 用友NC JiuQiClientReqDispatch 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NweHi2G4oX9YESz3EPJ5hNO3cEu4BeXxmD2Nplk30osCnoXmJhekDtnnWK8Ull8sKWRvfMv9eF546uGaci-YaMsWCAL_trOmFsFJdW6h_En3e3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：用友NC
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

用友NC存在远程代码执行漏洞，该漏洞是由于应用程序对需要反序列化的数据没有经过充分验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2930054.html
- https://blog.csdn.net/m0_46699477/article/details/129997910
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://stack.chaitin.com/poc/detail/4161
- https://www.zhujib.com/bai-du-yun-fang-hu-4-yue-gui-ze-ku-zai-sheng-ji-xin-zeng-40-tiao-gui-ze-jing-zhun.html
