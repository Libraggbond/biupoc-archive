---
title: 赛蓝企业管理系统 ReadTxtLog 任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: 赛蓝
product: 赛蓝企业管理系统
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jfShY3U0XpghsAljtrEfvqr-YM9RuHF2rj6YQKb_AtZcAoDxRHT3z9O7E4UjbVtZBsiG_9RhS3ba_Psb-i8gYzabLs04nwKu5gRqI3Vyq7ksEhSX9WKc
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FReadTxtLog%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FReadTxtLog%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7559.html
- https://blog.csdn.net/wuwenshequ/article/details/142100113
- https://cn-sec.com/archives/2952318.html
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/2941367.html
- https://www.ddpoc.com/DVB-2026-11334.html
- https://zhuanlan.zhihu.com/p/710787239
- https://bbs.decoyit.com/thread-775-1-1.html
- https://cn-sec.com/archives/3014635.html
- https://hcnote.cn/2024/07/23/11244.html
- https://gitea.com/Run0nceEx/POC
- https://zhuanlan.zhihu.com/p/1990942848875528611
---

# 赛蓝企业管理系统 ReadTxtLog 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jfShY3U0XpghsAljtrEfvqr-YM9RuHF2rj6YQKb_AtZcAoDxRHT3z9O7E4UjbVtZBsiG_9RhS3ba_Psb-i8gYzabLs04nwKu5gRqI3Vyq7ksEhSX9WKc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：赛蓝企业管理系统
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

赛蓝企业管理系统存在任意文件读取漏洞。此漏洞是由于ReadTxtLog接口对用户上传的参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FReadTxtLog%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FReadTxtLog%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7559.html
- https://blog.csdn.net/wuwenshequ/article/details/142100113
- https://cn-sec.com/archives/2952318.html
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/2941367.html
- https://www.ddpoc.com/DVB-2026-11334.html
- https://zhuanlan.zhihu.com/p/710787239
- https://bbs.decoyit.com/thread-775-1-1.html
- https://cn-sec.com/archives/3014635.html
- https://hcnote.cn/2024/07/23/11244.html
- https://gitea.com/Run0nceEx/POC
- https://zhuanlan.zhihu.com/p/1990942848875528611
