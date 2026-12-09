---
title: 明腾CMS /mingteng/ueditor/imageup/savePath/public/upload/temp/pictitle/banner/dir/images.html 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 明腾CMS
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wr_3jnl7VdyEI7kj_TVve1TKbh_9ljPSltlluFnPnLir3eiZH3EWEGcOLpqOW_BusxX5LLQmvL4Z4MJIkmaxEHUzubNj1EWZhJyLdXngRP0m1LuM7fQGHd2-Sp4_qitgR3shG1b3g36m2TC6KtTXCgMTQreZc6EbmVXs4dT_xtvRiY1VRYHD
references:
- https://cn-sec.com/archives/3739313.html
- https://blog.csdn.net/weixin_45441315/article/details/119615248
- https://zhuanlan.zhihu.com/p/85265552
- https://www.cnblogs.com/wd404/p/17596762.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Ueditor-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93.md
- https://xsx.tw/exploit/3394/
- https://blog.csdn.net/zkaqlaoniao/article/details/137541390
---

# 明腾CMS /mingteng/ueditor/imageup/savePath/public/upload/temp/pictitle/banner/dir/images.html 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wr_3jnl7VdyEI7kj_TVve1TKbh_9ljPSltlluFnPnLir3eiZH3EWEGcOLpqOW_BusxX5LLQmvL4Z4MJIkmaxEHUzubNj1EWZhJyLdXngRP0m1LuM7fQGHd2-Sp4_qitgR3shG1b3g36m2TC6KtTXCgMTQreZc6EbmVXs4dT_xtvRiY1VRYHD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：明腾CMS
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

明腾 CMS 是一款专业的内容管理系统, 由于明腾 CMS 的验证不充分, 导致任意用户可以通过其后台编辑器接口来上传任意类型的文件, 进而导致命令执行等漏洞的产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3739313.html
- https://blog.csdn.net/weixin_45441315/article/details/119615248
- https://zhuanlan.zhihu.com/p/85265552
- https://www.cnblogs.com/wd404/p/17596762.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Ueditor-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93.md
- https://xsx.tw/exploit/3394/
- https://blog.csdn.net/zkaqlaoniao/article/details/137541390
