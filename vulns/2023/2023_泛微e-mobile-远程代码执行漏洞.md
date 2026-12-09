---
title: 泛微E-Mobile 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 泛微
product: 泛微E-Mobile
published: '2023-11-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CZl-uZQRKF837l1kaVnKp3qymq6XyjN9lwL4UqSVaIcdU7tq8KFbwW5sYBt5eecGO9SbmgZxLYkcMY7wH5joYWnj
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-Mobile%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0error%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%BC%A5%E5%A4%A9%E5%AE%89%E5%85%A8%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-8-5-%E6%B3%9B%E5%BE%AEE-Mobile%206.0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/646128046
- https://www.cnblogs.com/pursue-security/p/17672543.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AEe-mobile%20ognl%E6%B3%A8%E5%85%A5/
- https://blog.csdn.net/qq_41904294/article/details/137379156
- https://cn-sec.com/archives/3394741.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-MobileServer%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137741376
- https://cn-sec.com/archives/3291085.html
- https://cn-sec.com/archives/1940961.html
---

# 泛微E-Mobile 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CZl-uZQRKF837l1kaVnKp3qymq6XyjN9lwL4UqSVaIcdU7tq8KFbwW5sYBt5eecGO9SbmgZxLYkcMY7wH5joYWnj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：泛微E-Mobile
- **收录日期**：2023-11-16
- **PoC 状态**：Not yet public

## 描述

泛微E-Mobile 存在远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-Mobile%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0error%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%BC%A5%E5%A4%A9%E5%AE%89%E5%85%A8%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-8-5-%E6%B3%9B%E5%BE%AEE-Mobile%206.0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/646128046
- https://www.cnblogs.com/pursue-security/p/17672543.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AEe-mobile%20ognl%E6%B3%A8%E5%85%A5/
- https://blog.csdn.net/qq_41904294/article/details/137379156
- https://cn-sec.com/archives/3394741.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-MobileServer%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137741376
- https://cn-sec.com/archives/3291085.html
- https://cn-sec.com/archives/1940961.html
