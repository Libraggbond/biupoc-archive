---
title: 科荣 AIO 管理系统 /ReadFile接口 tempFile参数 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 科荣AIO管理系统
published: '2024-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Tdz4G7UIbF3SMMBfJVj8tP4bJekpbEJ5d62nW92hekdS7sY76b9yM4iFp85sOG5KZxe57vYUsZQeGh-Q1ILx1iizIvG1MaNPXMSznoIK5i9jpnUSdG1FHRhtwgZx5UCurnX1JDxxlrMKDw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3AIO-ReadFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/yutons/POC/blob/main/%E7%A7%91%E8%8D%A3AIO-ReadFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/fushuang333/article/details/135320903
- https://cn-sec.com/archives/2338524.html
- https://gitea.com/Run0nceEx/POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://ddpoc.com/news.html
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
---

# 科荣 AIO 管理系统 /ReadFile接口 tempFile参数 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tdz4G7UIbF3SMMBfJVj8tP4bJekpbEJ5d62nW92hekdS7sY76b9yM4iFp85sOG5KZxe57vYUsZQeGh-Q1ILx1iizIvG1MaNPXMSznoIK5i9jpnUSdG1FHRhtwgZx5UCurnX1JDxxlrMKDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：科荣AIO管理系统
- **收录日期**：2024-04-23
- **PoC 状态**：Not yet public

## 描述

科荣 AIO 管理系统 /ReadFile?tempFile接口处存在任意文件读取漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3AIO-ReadFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/yutons/POC/blob/main/%E7%A7%91%E8%8D%A3AIO-ReadFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/fushuang333/article/details/135320903
- https://cn-sec.com/archives/2338524.html
- https://gitea.com/Run0nceEx/POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://ddpoc.com/news.html
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
