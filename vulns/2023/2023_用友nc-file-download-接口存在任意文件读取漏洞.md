---
title: 用友NC /file/download 接口存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2023-10-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X85dXbyQKc7PNTXnEK2o_eCd-mxbP465u8yCrfzibPp1P7A-99i9HobpoB0XXYMULBDq2vqKflDULUrl4pQMb8U4G94ZXCrjLNvWqfcQwH2dH5jKZQyf
references:
- https://github.com/zan8in/pocwiki/blob/main/%E7%94%A8%E5%8F%8BNC%E7%9A%84download%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_44905116/article/details/135741511
- https://www.cnblogs.com/pursue-security/p/17764545.html
- https://cn-sec.com/archives/2232588.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FprintBill%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- http://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-ren-yi-wen-jian-du-qu-lou-dong.html
---

# 用友NC /file/download 接口存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X85dXbyQKc7PNTXnEK2o_eCd-mxbP465u8yCrfzibPp1P7A-99i9HobpoB0XXYMULBDq2vqKflDULUrl4pQMb8U4G94ZXCrjLNvWqfcQwH2dH5jKZQyf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2023-10-09
- **PoC 状态**：Not yet public

## 描述

用友NC download任意文件读取漏洞，攻击者可获取系统敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E7%94%A8%E5%8F%8BNC%E7%9A%84download%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_44905116/article/details/135741511
- https://www.cnblogs.com/pursue-security/p/17764545.html
- https://cn-sec.com/archives/2232588.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FprintBill%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- http://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-ren-yi-wen-jian-du-qu-lou-dong.html
