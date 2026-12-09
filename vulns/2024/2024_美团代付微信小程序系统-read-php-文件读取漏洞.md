---
title: 美团代付微信小程序系统 read.php 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: ''
product: 美团代付微信小程序系统
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/coB8t3tlebxt-fQNia7VAbMK70HyYFtbNG427Egoy-Krw7uDYoZZ0crGZDCSEebE0U3TrCYsTQU8x1OYQnB72ylvmRnzGpkQxBpqYj5v8o2H8Zc_sa-YaA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BE%8E%E5%9B%A2%E4%BB%A3%E4%BB%98%E5%BE%AE%E4%BF%A1%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9F/%E7%BE%8E%E5%9B%A2%E4%BB%A3%E4%BB%98%E5%BE%AE%E4%BF%A1%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9Fread.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_66337699/article/details/159291481
- https://github.com/Nriver/wy876-POC
- https://github.com/Sec-Fork/POC-20250106
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 美团代付微信小程序系统 read.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/coB8t3tlebxt-fQNia7VAbMK70HyYFtbNG427Egoy-Krw7uDYoZZ0crGZDCSEebE0U3TrCYsTQU8x1OYQnB72ylvmRnzGpkQxBpqYj5v8o2H8Zc_sa-YaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：美团代付微信小程序系统
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

美团代付微信小程序系统是美团点评旗下的一款基于微信小程序技术开发的应用程序功能之一，它允许用户方便快捷地请求他人为自己支付订单费用。随着移动支付的普及和微信小程序的广泛应用，美团作为中国领先的本地生活服务平台，推出了代付功能，以满足用户多样化的支付需求。通过微信小程序，用户可以轻松实现代付操作，无需跳转到其他应用或网页，提高了支付的便捷性和效率。前台支持购物车，个人中心，多选项等功能 ，后台支持推广，代理管理，菜品管理，积分明细，订单管理，模板，支付通道管理等功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BE%8E%E5%9B%A2%E4%BB%A3%E4%BB%98%E5%BE%AE%E4%BF%A1%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9F/%E7%BE%8E%E5%9B%A2%E4%BB%A3%E4%BB%98%E5%BE%AE%E4%BF%A1%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9Fread.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_66337699/article/details/159291481
- https://github.com/Nriver/wy876-POC
- https://github.com/Sec-Fork/POC-20250106
- https://zhuanlan.zhihu.com/p/1932214870562047555
