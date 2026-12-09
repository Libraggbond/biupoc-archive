---
title: Apache ActiveMQ PUT 方法任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: apache
product: EMQ
published: '2016-06-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XHJGxBw8MkEkFGLq_uS5wg1PTyO-k0yHe0LUPVhWoLalV2vlc8hILU93lKwFzuzT34K-kIOQBK0HLy7DyXb4FeFdXkaMc-1vdMOhtsg
references:
- https://github.com/BaizeSec/bylibrary/blob/main/docs/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/ActiveMQ/ActiveMQ%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_74790320/article/details/136288947
- https://www.cnblogs.com/lijingrong/p/13672092.html
- https://stack.chaitin.com/vuldb/detail/d03b39f4-5a8b-4c90-b97e-4d38f165422d
- https://cloud.tencent.com/developer/article/2155020
- https://zhuanlan.zhihu.com/p/687546762
- https://nvd.nist.gov/vuln/detail/cve-2016-3088
- https://avd.aliyun.com/detail?id=AVD-2016-3088
- https://www.exploit-db.com/exploits/42283
- https://www.cnblogs.com/yuzly/p/11278131.html
---

# Apache ActiveMQ PUT 方法任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XHJGxBw8MkEkFGLq_uS5wg1PTyO-k0yHe0LUPVhWoLalV2vlc8hILU93lKwFzuzT34K-kIOQBK0HLy7DyXb4FeFdXkaMc-1vdMOhtsg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：EMQ
- **收录日期**：2016-06-02
- **PoC 状态**：Not yet public

## 描述

Apache ActiveMQ Fileserver 允许攻击者上传恶意文件，并在受影响系统上执行远程代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/BaizeSec/bylibrary/blob/main/docs/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/ActiveMQ/ActiveMQ%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_74790320/article/details/136288947
- https://www.cnblogs.com/lijingrong/p/13672092.html
- https://stack.chaitin.com/vuldb/detail/d03b39f4-5a8b-4c90-b97e-4d38f165422d
- https://cloud.tencent.com/developer/article/2155020
- https://zhuanlan.zhihu.com/p/687546762
- https://nvd.nist.gov/vuln/detail/cve-2016-3088
- https://avd.aliyun.com/detail?id=AVD-2016-3088
- https://www.exploit-db.com/exploits/42283
- https://www.cnblogs.com/yuzly/p/11278131.html
